"""Prompt enhancement service with 3-step chaining pipeline."""
import logging
from .ai_client import OpenRouterClient, AIClientError
from .system_prompts import (
    SYSTEM_PROMPTS,
    CRITIQUE_SYSTEM_PROMPT,
    REFINE_SYSTEM_PROMPT,
)

logger = logging.getLogger("prompts")


class PromptEnhancer:
    """Enhances raw user prompts through a multi-step AI pipeline.

    Pipeline:
        1. Enhance: Rewrite the raw prompt using a mode-specific system prompt
        2. Critique: AI reviews the enhanced prompt for gaps and weaknesses
        3. Refine: AI produces the final version incorporating critique feedback
    """

    VALID_MODES = list(SYSTEM_PROMPTS.keys())

    def __init__(self):
        self.client = OpenRouterClient()

    def enhance(self, raw_prompt: str, mode: str) -> str:
        """Run the full 3-step enhancement pipeline.

        Args:
            raw_prompt: The user's original, unstructured prompt.
            mode: The enhancement mode (e.g., 'senior_engineer', 'debugging').

        Returns:
            The final, refined enhanced prompt.

        Raises:
            ValueError: If the mode is invalid.
            AIClientError: If any AI call fails.
        """
        if mode not in self.VALID_MODES:
            raise ValueError(
                f"Invalid mode '{mode}'. Valid modes: {', '.join(self.VALID_MODES)}"
            )

        logger.info("Starting enhancement pipeline (mode=%s)", mode)

        # Step 1: Initial enhancement
        logger.debug("Step 1/3: Enhancing prompt...")
        system_prompt = SYSTEM_PROMPTS[mode]
        enhanced = self.client.complete(
            system_prompt=system_prompt,
            user_message=raw_prompt,
            temperature=0.7,
        )

        # Step 2: Critique the enhanced prompt
        logger.debug("Step 2/3: Critiquing enhanced prompt...")
        critique = self.client.complete(
            system_prompt=CRITIQUE_SYSTEM_PROMPT,
            user_message=f"Please critique this enhanced prompt:\n\n{enhanced}",
            temperature=0.5,
        )

        # Step 3: Refine based on critique
        logger.debug("Step 3/3: Refining based on critique...")
        refined = self.client.complete(
            system_prompt=REFINE_SYSTEM_PROMPT,
            user_message=(
                f"Original enhanced prompt:\n\n{enhanced}\n\n"
                f"---\n\nCritique:\n\n{critique}"
            ),
            temperature=0.6,
        )

        logger.info("Enhancement pipeline complete (%d chars)", len(refined))
        return refined
