"""Reusable OpenRouter API client with retry logic."""
import logging
import time
import requests
from django.conf import settings

logger = logging.getLogger("prompts")


class AIClientError(Exception):
    """Raised when the AI API call fails after all retries."""
    pass


class OpenRouterClient:
    """HTTP client for OpenRouter's chat completion API.

    Handles authentication, retries with exponential backoff,
    and structured error messages.
    """

    MAX_RETRIES = 3
    BASE_BACKOFF_SECONDS = 1.0

    def __init__(self):
        self.api_key = settings.OPENROUTER_API_KEY
        self.model = settings.OPENROUTER_MODEL
        self.base_url = settings.OPENROUTER_BASE_URL

        if not self.api_key:
            raise AIClientError(
                "OPENROUTER_API_KEY is not set. "
                "Please add it to your .env file."
            )

    def complete(self, system_prompt: str, user_message: str, temperature: float = 0.7) -> str:
        """Send a chat completion request and return the assistant's response.

        Args:
            system_prompt: Instructions for the AI's behavior.
            user_message: The user's input to process.
            temperature: Controls randomness (0.0 = deterministic, 1.0 = creative).

        Returns:
            The assistant's response text.

        Raises:
            AIClientError: If the request fails after all retries.
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:3000",
            "X-Title": "AI Prompt Enhancer",
        }

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            "temperature": temperature,
            "max_tokens": 4096,
        }

        last_error = None
        for attempt in range(1, self.MAX_RETRIES + 1):
            try:
                logger.debug(
                    "AI request attempt %d/%d (model=%s, temp=%.1f)",
                    attempt, self.MAX_RETRIES, self.model, temperature,
                )

                response = requests.post(
                    self.base_url,
                    json=payload,
                    headers=headers,
                    timeout=60,
                )

                if response.status_code == 429:
                    # Rate limited — wait and retry
                    wait = self.BASE_BACKOFF_SECONDS * (2 ** (attempt - 1))
                    logger.warning("Rate limited. Retrying in %.1fs...", wait)
                    time.sleep(wait)
                    continue

                response.raise_for_status()
                data = response.json()

                content = data["choices"][0]["message"]["content"]
                logger.debug("AI response received (%d chars)", len(content))
                return content.strip()

            except requests.exceptions.Timeout:
                last_error = "Request timed out after 60 seconds"
                logger.warning("Timeout on attempt %d", attempt)
            except requests.exceptions.ConnectionError:
                last_error = "Could not connect to OpenRouter API"
                logger.warning("Connection error on attempt %d", attempt)
            except requests.exceptions.HTTPError as e:
                last_error = f"HTTP {e.response.status_code}: {e.response.text[:200]}"
                logger.warning("HTTP error on attempt %d: %s", attempt, last_error)
            except (KeyError, IndexError) as e:
                last_error = f"Unexpected API response format: {e}"
                logger.error("Parse error: %s | Response: %s", e, response.text[:300])
                break  # Don't retry on parse errors

            # Exponential backoff before retry
            if attempt < self.MAX_RETRIES:
                wait = self.BASE_BACKOFF_SECONDS * (2 ** (attempt - 1))
                time.sleep(wait)

        raise AIClientError(f"AI request failed after {self.MAX_RETRIES} attempts: {last_error}")
