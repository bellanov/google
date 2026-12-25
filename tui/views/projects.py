"""Projects View."""

from textual.containers import Container
from textual.widgets import (
    Markdown,
)


def get_projects_view() -> Container:
    """Builds the projects view with a placeholder until data loads."""
    return Container(Markdown("Loading Projects..."), id="projects")
