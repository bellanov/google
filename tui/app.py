"""Terminal User Interface (TUI)."""

from textual import work
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.widgets import (
    Footer,
    Markdown,
    TabbedContent,
    TabPane,
)

from tui.controllers.folders import get_folders_markdown
from tui.controllers.project import get_projects_markdown
from tui.views.folders import get_folders_view
from tui.views.header import get_organization_view
from tui.views.projects import get_projects_view

COMPONENTS = {
    "Tabs": {
        "Folders": get_folders_view(),
        "Projects": get_projects_view(),
    },
    "Header": {
        "Google": get_organization_view(),
    },
}


class TUIApp(App):
    CSS_PATH = "app.tcss"

    BINDINGS = [Binding(key="q", action="quit", description="Quit the app")]

    def compose(self) -> ComposeResult:
        yield COMPONENTS["Header"]["Google"]

        with TabbedContent():
            for tab in COMPONENTS["Tabs"]:
                with TabPane(tab):
                    yield COMPONENTS["Tabs"][tab]

        yield Footer()

    def on_mount(self) -> None:
        self.load_folders()
        self.load_projects()

    @work(thread=True)
    def load_folders(self) -> None:
        markdown = get_folders_markdown()  # blocking GCP calls, off the UI thread
        self.call_from_thread(
            self.query_one("#folders Markdown", Markdown).update, markdown
        )

    @work(thread=True)
    def load_projects(self) -> None:
        markdown = get_projects_markdown()
        self.call_from_thread(
            self.query_one("#projects Markdown", Markdown).update, markdown
        )


if __name__ == "__main__":
    app = TUIApp()
    app.run()
