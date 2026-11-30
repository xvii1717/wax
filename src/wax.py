import argparse
import os
import random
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

    # wax show <id>
    show_parser = subparsers.add_parser("show", help="Show details for a record")
    show_parser.add_argument("id", type=int, help="Discogs release ID")

    # wax remove <id>
    remove_parser = subparsers.add_parser("remove", help="Remove a record from your crate")
    remove_parser.add_argument("id", type=int, help="Discogs release ID")

    # wax auth
    subparsers.add_parser("auth", help="Check Discogs authentication status")

    # wax list [--genre ...] [--style ...] [--decade ...]
    list_parser = subparsers.add_parser("list", help="View your crate")
    list_parser.add_argument("--genre", help="Filter by genre (e.g., rock, jazz)")
    list_parser.add_argument("--style", help="Filter by style (e.g., folk, soul)")
    list_parser.add_argument("--decade", type=int, help="Filter by decade (e.g., 1970, 2010)")

    # wax pick [--genre ...] [--style ...] [--decade ...]
    pick_parser = subparsers.add_parser("pick", help="Pick a random record to spin")
    pick_parser.add_argument("--genre", help="Filter by genre")
    pick_parser.add_argument("--style", help="Filter by style")
    pick_parser.add_argument("--decade", type=int, help="Filter by decade (e.g., 1970, 2010)")

    args = parser.parse_args()

    #Handle the commands based on user input
    if args.command == "list":
        #Load the create and filter it based on the provided genre, style, and decade arguments, 
        #then display the filtered crate or a message if no records match
        crate = filter_crate(
            load_crate(),
            genre=args.genre,
            style=args.style,
            decade=args.decade,
        )
        if not crate:
            print("No records match those filters.")
        else:
            show_crate(crate)
    elif args.command == "pick":
        #Load the crate and filter it based on the provided genre, style, and decade arguments,
        #then randomly select a record from the filtered crate and display it, or a message if no records match
        crate = filter_crate(
            load_crate(),
            genre=args.genre,
            style=args.style,
            decade=args.decade,
        )
        if not crate:
            print("No records match those filters.")
        else:
            chosen = random.choice(crate)
            print("Spin this next:")
            show_record(chosen)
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
    #Search for vinyl releases on Discogs based on the provided query, display the top match, 
    #and prompt the user to add it to their crate or view more results. 
    #If the user chooses to add a record, fetch its details and add it to the crate if it's not already present.
    releases = search_releases(query)
    if not releases:
        print(f"No vinyl releases found for '{query}'.")
        return

    #Display the top match and prompt the user for their choice
    top = releases[0]
    formats = ", ".join(top.get("format", []))
    print(f"Top match: {top.get('title')} ({top.get('year', 'N/A')}) [{formats}]")
    choice = input("Add this? [y]es / [n]o / [m]ore: ").strip().lower()

    #Handle the user's choice to add the top match, view more results, or cancel the operation.
    if choice == "y":
        chosen = top
    #Handle the user's choice to view more results, allowing them to select a specific release from the list or cancel the operation.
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

    #Fetch the full release details for the chosen record and attempt to add it to the crate, 
    #displaying a message indicating whether the addition was successful or if the record was already present.
    record = get_release(chosen["id"])
    if add_record(record):
        print(f"Added '{record['title']}' to your crate!")
    else:
        print(f"'{record['title']}' is already in your crate.")

def handle_auth():
    #Handle the user's choice to view more results, allowing them to select a specific release from the list or cancel the operation.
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

def filter_crate(crate, genre=None, style=None, decade=None):
    """Filter records by genre, style, and/or decade (e.g., 2010 or 1990)."""
    results = crate

    #Filter the crate based on the provided genre, style, and decade arguments, returning a list of records that match the specified criteria.
    if genre:
        g = genre.lower()
        results = [
            r for r in results
            if any(g in item.lower() for item in r.get("genres", []))
        ]

    #Filter the crate based on the provided style argument, returning a list of records that match the specified style.
    if style:
        s = style.lower()
        results = [
            r for r in results
            if any(s in item.lower() for item in r.get("styles", []))
        ]

    if decade:
        # Normalize inputs like "1990s" or "90s" -> 1990, or exact int like 2010
        start_year = (decade // 10) * 10
        end_year = start_year + 9
        results = [
            r for r in results
            if isinstance(r.get("year"), int) and start_year <= r["year"] <= end_year
        ]

    return results

if __name__ == "__main__":
    main()