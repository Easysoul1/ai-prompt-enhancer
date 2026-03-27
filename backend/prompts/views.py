"""API views for prompt enhancement and history."""
import logging
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import PromptHistory
from .serializers import EnhanceRequestSerializer, PromptHistorySerializer
from .services.enhancer import PromptEnhancer
from .services.ai_client import AIClientError

logger = logging.getLogger("prompts")


@api_view(["POST"])
def enhance_prompt(request):
    """Enhance a raw prompt using the AI pipeline.

    Accepts: { "prompt": "...", "mode": "senior_engineer" }
    Returns: { "enhanced_prompt": "..." }
    """
    serializer = EnhanceRequestSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(
            {"error": "Invalid input", "details": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )

    raw_prompt = serializer.validated_data["prompt"]
    mode = serializer.validated_data["mode"]

    try:
        enhancer = PromptEnhancer()
        enhanced = enhancer.enhance(raw_prompt, mode)
        return Response({"enhanced_prompt": enhanced})

    except AIClientError as e:
        logger.error("AI client error: %s", e)
        return Response(
            {"error": "AI service unavailable. Please try again later."},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )
    except Exception as e:
        logger.exception("Unexpected error during enhancement")
        return Response(
            {"error": "An unexpected error occurred."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


@api_view(["GET"])
def prompt_history(request):
    """Return the list of saved prompt history entries (most recent first)."""
    history = PromptHistory.objects.all()[:50]
    serializer = PromptHistorySerializer(history, many=True)
    return Response(serializer.data)


@api_view(["POST"])
def save_prompt(request):
    """Save an original/enhanced prompt pair to history.

    Accepts: { "original_prompt": "...", "enhanced_prompt": "...", "mode": "..." }
    """
    serializer = PromptHistorySerializer(data=request.data)
    if not serializer.is_valid():
        return Response(
            {"error": "Invalid input", "details": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)
