"""Folder Model."""

from pydantic import Field

from tui.models.camel_case import CamelCaseModel

GCP_FOLDER_NAME = r"^(folders|organizations)/[0-9]+$"


class Folder(CamelCaseModel):
    """Represents a folder.

    Attributes:
        id: The ID of the folder.
        name: The name of the folder.
    """

    name: str = Field(..., pattern=GCP_FOLDER_NAME)
    parent: str = Field(..., pattern=GCP_FOLDER_NAME)


class GCPFolder(CamelCaseModel):
    """Represents a GCP folder.

    Attributes:
        name: The name of the folder.
        parent: The parent of the folder.
        display_name: The display name of the folder.
    """

    parent: Folder
    children: list[Folder] = []
