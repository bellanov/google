import argparse
import sys

from google.api_core.exceptions import GoogleAPICallError
from google.auth.exceptions import DefaultCredentialsError
from google.cloud import resourcemanager_v3


def print_folders(client, parent, depth=0):
    folders = client.list_folders(request={"parent": parent})

    for folder in folders:
        print(f'{"  " * depth}{folder.display_name} ({folder.name})')
        print_folders(client, folder.name, depth + 1)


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
        print_folders(client, args.parent, depth=1)
    except (GoogleAPICallError, DefaultCredentialsError) as exc:
        print(f"Error listing folders: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())