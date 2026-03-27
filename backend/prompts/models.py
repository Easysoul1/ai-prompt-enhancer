"""Prompt history model for storing enhanced prompts."""
from django.db import models


class PromptHistory(models.Model):
    """Stores original and enhanced prompt pairs for later reuse."""

    MODE_CHOICES = [
        ("senior_engineer", "Senior Engineer"),
        ("debugging", "Debugging"),
        ("system_design", "System Design / Architect"),
        ("code_review", "Code Review"),
        ("general_writing", "General Writing"),
    ]

    original_prompt = models.TextField(help_text="The raw user prompt")
    enhanced_prompt = models.TextField(help_text="The AI-enhanced prompt")
    mode = models.CharField(max_length=30, choices=MODE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Prompt histories"

    def __str__(self):
        return f"[{self.mode}] {self.original_prompt[:60]}..."
