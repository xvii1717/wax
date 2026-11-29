import argparse
import os
from getpass import getpass
from ui import show_search_results, show_crate, show_record
from discogs import search_releases, get_release
from storage import load_crate, add_record, remove_record, save_crate
from dotenv import load_dotenv, set_key

def main():
    parser = argparse.ArgumentParser(prog="wax", description="Manage your vinyl crate.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # wax add <query>
    add_parser = subparsers.add_parser("add", help="Search Discogs and add a record")
    add_parser.add_argument("query", nargs="+", help="Album or artist to search for")

    # wax list
    subparsers.add_parser("list", help="View your crate")

    # wax show <id>
    show_parser = subparsers.add_parser("show", help="Show details for a record")
    show_parser.add_argument("id", type=int, help="Discogs release ID")

    # wax remove <id>
    remove_parser = subparsers.add_parser("remove", help="Remove a record from your crate")
    remove_parser.add_argument("id", type=int, help="Discogs release ID")

    # wax auth
    subparsers.add_parser("auth", help="Check Discogs authentication status")

    args = parser.parse_args()

    #Handle the commands based on user input
    if args.command == "list":
        #Load the crate and display its contents in a table format
        show_crate(load_crate())
    elif args.command == "show":
        #Load the crate and find the record with the specified ID, then display its details if found
        crate = load_crate()
        record = next((r for r in crate if r.get("id") == args.id), None)
        if record:
            show_record(record)
        else:
            print(f"Record {args.id} not found in your crate.")
    elif args.command == "remove":
        #Load the crate and attempt to remove the record with the specified ID, displaying a message indicating whether the removal was successful
        if remove_record(args.id):
            print(f"Removed record {args.id} from your crate.")
        else:
            print(f"Record {args.id} not found in your crate.")
    elif args.command == "add":
        handle_add(" ".join(args.query))
    elif args.command == "auth":
        handle_auth()


def handle_add(query):
    releases = search_releases(query)
    if not releases:
        print(f"No vinyl releases found for '{query}'.")
        return

    top = releases[0]
    formats = ", ".join(top.get("format", []))
    print(f"Top match: {top.get('title')} ({top.get('year', 'N/A')}) [{formats}]")
    choice = input("Add this? [y]es / [n]o / [m]ore: ").strip().lower()

    if choice == "y":
        chosen = top
    elif choice == "m":
        show_search_results(releases)
        pick = input(f"Enter a number (1-{len(releases)}) or 'q' to cancel: ").strip().lower()
        if pick == "q" or not pick.isdigit() or not (1 <= int(pick) <= len(releases)):
            print("Cancelled.")
            return
        chosen = releases[int(pick) - 1]
    else:
        print("Cancelled.")
        return

    record = get_release(chosen["id"])
    if add_record(record):
        print(f"Added '{record['title']}' to your crate!")
    else:
        print(f"'{record['title']}' is already in your crate.")

def handle_auth():
    load_dotenv()
    if os.getenv("DISCOG_AUTH_TOKEN"):
        overwrite = input("A Discogs token is already set. Overwrite it? [y/n]: ").strip().lower()
        if overwrite != "y":
            print("Cancelled.")
            return

    token = getpass("Enter your Discogs Personal Access Token: ").strip()
    if not token:
        print("No token entered. Cancelled.")
        return

    set_key(".env", "DISCOG_AUTH_TOKEN", token)
    print("Discogs token saved to .env!")

if __name__ == "__main__":
    main()