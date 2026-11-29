from rich import box
from rich.console import Console, Group
from rich.table import Table
from rich.panel import Panel
from rich.rule import Rule

console = Console()

#Displays the first five search results from Discogs in a table format, 
#with the index number, title, year, country, label, format, and catalog number for each release
def show_search_results(results):
    
    #Create a table with the appropriate columns and styles for displaying the search results
    table = Table(title="Discog Search Results")
    table.add_column("#", justify="right", style="cyan", no_wrap=True)
    table.add_column("Title", style="bold")
    table.add_column("Year", style="green")
    table.add_column("Country", style="magenta")
    table.add_column("Label", style="blue")
    table.add_column("Format", style="yellow")
    table.add_column("Cat#", style="red")

    #Iterate through the search results and add each release to the table, formatting the data as necessary
    for(index, item) in enumerate(results, start=1):
        formats = ", ".join(item.get("format", []))
        labels = item.get("label", [])
        label = labels[0] if labels else "N/A"
        country = item.get("country", "N/A")
        #Add a row to the table for each release, using the index number, title, year, country, label, format, and catalog number
        table.add_row(
            str(index),
            item.get("title", "N/A"),
            str(item.get("year", "N/A")),
            country,
            label,
            formats,
            str(item.get("catno", "N/A"))
        )
    #Print the table to the console, displaying the search results in a clear and organized format
    console.print(table)

#Displays the contents of the crate in a table format, with the ID, title, artists, year, genre, and style for each record
def show_crate(crate):
    #Create a table with the appropriate columns and styles for displaying the crate contents
    table = Table(title="Your Crate")
    table.add_column("ID", justify="right", style="cyan", no_wrap=True)
    table.add_column("Title", style="bold")
    table.add_column("Artists", style="green")
    table.add_column("Year", style="magenta")
    table.add_column("Genre", style="yellow")
    table.add_column("Style", style="purple")

    #Iterate through the crate and add each record to the table, formatting the data as necessary
    for(index, item) in enumerate(crate, start=1):
        formats = ", ".join(item.get("format", []))
        artists = item.get("artists", "N/A")
        genres = ", ".join(item.get("genres", []))
        styles = ", ".join(item.get("styles", []))
        table.add_row(
            str(item.get("id", "N/A")),
            item.get("title", "N/A"),
            artists,
            str(item.get("year", "N/A")),
            genres,
            styles
        )

    console.print(table)

#Displays the details of a specific record in a panel format, with the title, artists, year, genres, styles, and tracklist for the record
def show_record(record):
    #Create a formatted string with the record details, including the title, artists, year, genres, and styles
    info = (
        f"[bold]{record.get('title', 'Unknown')}[/bold]\n"
        f"[green]Artist: {record.get('artists', 'Unknown')}[/green]\n"
        f"[blue]Year: {record.get('year', 'N/A')}  |  ID: {record.get('id', 'N/A')}[/blue]\n"
        f"[magenta]Genres: {', '.join(record.get('genres', [])) or 'N/A'}[/magenta]\n"
        f"[yellow]Styles: {', '.join(record.get('styles', [])) or 'N/A'}[/yellow]"
    )
    #Create a table to display the tracklist for the record, with the position, title, and duration for each track
    table = Table(box=box.SIMPLE, show_edge=False, expand=True)
    table.add_column("Pos", style="cyan", justify="right", no_wrap=True)
    table.add_column("Title", style="bold")
    table.add_column("Duration", style="green", justify="right")

    #Iterate through the tracklist for the record and add each track to the table, formatting the data as necessary
    for track in record.get("tracklist", []):
        duration = track.get("duration") or "--:--"
        table.add_row(
            str(track.get("position", "")),
            str(track.get("title", "Unknown")),
            str(duration),
        )
    #Create a group to display the record details and tracklist in a panel format, with the record details at the top and the tracklist below
    content = Group(info, Rule(style="dim"), table)
    console.print(Panel(content, title="Record Details", expand=False))