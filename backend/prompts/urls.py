"""URL routing for the prompts API."""
from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r"^enhance/?$", views.enhance_prompt, name="enhance-prompt"),
    re_path(r"^history/?$", views.prompt_history, name="prompt-history"),
    re_path(r"^save/?$", views.save_prompt, name="save-prompt"),
]
