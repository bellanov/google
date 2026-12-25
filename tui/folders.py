import argparse
import json
import sys

from google.api_core.exceptions import GoogleAPICallError
from google.auth.exceptions import DefaultCredentialsError
from google.cloud import resourcemanager_v3


def print_folders(client, parent, depth=0):
    folders = client.list_folders(request={"parent": parent})

    folders_map = {}

    for folder in folders:
        print(f'{"  " * depth}{folder.display_name} ({folder.name})')
        folders_map[folder.name] = folder
        child_folders_map = print_folders(client, folder.name, depth + 1)
        folders_map.update(child_folders_map)
    return folders_map


def build_tree(client, parent):
    return {
        folder.name: {
            "display_name": folder.display_name,
            "children": build_tree(client, folder.name),
        }
        for folder in client.list_folders(request={"parent": parent})
    }


def main():
    parser = argparse.ArgumentParser(description="List GCP folders recursively.")
    parser.add_argument(
        "parent",
        help="Starting organization or folder, e.g. organizations/123456789",
    )
    args = parser.parse_args()

    try:
        client = resourcemanager_v3.FoldersClient()
        print(args.parent)
        # print_folders(client, args.parent, depth=1)

        print(json.dumps(build_tree(client, args.parent), indent=2))
    except (GoogleAPICallError, DefaultCredentialsError) as exc:
        print(f"Error listing folders: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
