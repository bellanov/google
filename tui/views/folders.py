"""Folder View."""

from textual.containers import Container
from textual.widgets import (
    Markdown,
)


def get_folders_view() -> Container:
    """Builds the folders view with a placeholder until data loads."""
    return Container(
        Markdown("Loading Folders..."),
        id="folders",
    )
