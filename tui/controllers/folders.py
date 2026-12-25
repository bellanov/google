"""Folder Controller."""

import json
from concurrent.futures import ThreadPoolExecutor, as_completed

from google.cloud import resourcemanager_v3
from tui.models.settings import SETTINGS

GCP_ORGANIZATION = SETTINGS.gcp_organization


def build_tree(client, parent, max_workers=16):
    def list_children(parent_name):
        return list(client.list_folders(request={"parent": parent_name}))

    tree = {}
    frontier = [(parent, tree)]  # (parent name, dict to fill with its children)

    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        while frontier:
            futures = {
                pool.submit(list_children, name): container
                for name, container in frontier
            }
            frontier = []
            for future in as_completed(futures):
                container = futures[future]
                for folder in future.result():
                    node = {"display_name": folder.display_name, "children": {}}
                    container[folder.name] = node
                    frontier.append((folder.name, node["children"]))
    return tree


def get_folders_markdown() -> str:
    """Generates a markdown representation of the organization's folder structure."""
    organization_tree = get_folders_for_organization()

    return f"""
```json
{json.dumps(organization_tree, indent=2)}
```
"""


def get_folders_for_organization() -> dict:
    """Retrieves the folder structure for the organization."""
    client = resourcemanager_v3.FoldersClient()
    organization_tree = build_tree(client, f"organizations/{GCP_ORGANIZATION}")
    return organization_tree
