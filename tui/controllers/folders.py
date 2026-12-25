"""Folder Controller."""

from google.cloud import resourcemanager_v3
from tui.models.folder import GCPFolder
from tui.models.settings import SETTINGS

GCP_ORGANIZATION = SETTINGS.gcp_organization


def get_folders(client, parent, depth=0):
    folders = client.list_folders(request={"parent": parent})
    folders_string = ""

    for folder in folders:
        folders_string += f'{"  " * depth}{folder.display_name} ({folder.name})\n'
        folders_string += get_folders(client, folder.name, depth + 1)
    return folders_string


def get_folders_for_organization():
    client = resourcemanager_v3.FoldersClient()
    organization_folders = get_folders(client, f"organizations/{GCP_ORGANIZATION}", depth=1)
    return organization_folders
