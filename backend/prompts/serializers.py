"""DRF serializers for prompt API."""
from rest_framework import serializers
from .models import PromptHistory


class EnhanceRequestSerializer(serializers.Serializer):
    """Validates the prompt enhancement request."""

    prompt = serializers.CharField(
        max_length=5000,
        min_length=3,
        help_text="The raw user prompt to enhance",
    )
    mode = serializers.ChoiceField(
        choices=[
            ("senior_engineer", "Senior Engineer"),
            ("debugging", "Debugging"),
            ("system_design", "System Design / Architect"),
            ("code_review", "Code Review"),
            ("general_writing", "General Writing"),
        ],
        help_text="Enhancement mode",
    )


class PromptHistorySerializer(serializers.ModelSerializer):
    """Serializes prompt history records."""

    class Meta:
        model = PromptHistory
        fields = ["id", "original_prompt", "enhanced_prompt", "mode", "created_at"]
        read_only_fields = ["id", "created_at"]
