"""Folder View."""

from textual.containers import Container
from textual.widgets import (
    Markdown,
)

from tui.controllers.folders import get_folders_for_organization


def get_folders_view() -> Container:
    """Builds the folders view."""
    return Container(
        Markdown(get_folders_for_organization()),
        id="folders",
    )
