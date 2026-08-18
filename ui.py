# =====================================================
# ui.py
# =====================================================

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich import box

console = Console()


# -------------------------------------------------
# Banner
# -------------------------------------------------

def banner():

    console.clear()

    console.print()

    console.print(

        Panel.fit(

            "[bold green]"
            "🌳 BPlusTree"
            "[/bold green]\n\n"

            "[white]"
            "Index • Search • Optimize"
            "[/white]",

            border_style="green"

        )

    )


# -------------------------------------------------
# Welcome
# -------------------------------------------------

def welcome():

    banner()

    console.print(

        Panel.fit(

            "[bold cyan]"
            "Welcome!"
            "[/bold cyan]\n\n"

            "Build and explore\n"

            "a B+ Tree database index.\n"

            "Insert, search, and\n"

            "visualize tree structure.",

            title="🚀 BPlusTree",

            border_style="cyan"

        )

    )


# -------------------------------------------------
# Insert Keys
# -------------------------------------------------

def insert_keys():

    values = Prompt.ask(

        "\nEnter keys (space separated)"

    )

    return [

        int(x)

        for x in values.split()

    ]


# -------------------------------------------------
# Search Key
# -------------------------------------------------

def search_key():

    return int(

        Prompt.ask(

            "\nSearch key"

        )

    )


# -------------------------------------------------
# Range Search
# -------------------------------------------------

def range_search():

    start = int(

        Prompt.ask(

            "\nStart key"

        )

    )

    end = int(

        Prompt.ask(

            "End key"

        )

    )

    return start, end


# -------------------------------------------------
# Search Result
# -------------------------------------------------

def search_result(

    key,

    found

):

    if found:

        console.print(

            Panel.fit(

                f"[bold green]"

                f"✅ Key {key} found."

                f"[/bold green]",

                border_style="green"

            )

        )

    else:

        console.print(

            Panel.fit(

                f"[bold red]"

                f"❌ Key {key} not found."

                f"[/bold red]",

                border_style="red"

            )

        )


# -------------------------------------------------
# Range Result
# -------------------------------------------------

def range_result(

    values

):

    table = Table(

        title="📋 Range Search",

        box=box.ROUNDED,

        header_style="bold green"

    )

    table.add_column(

        "Keys"

    )

    table.add_row(

        ", ".join(

            map(str, values)

        )

        if values

        else

        "No keys"

    )

    console.print(

        table

    )
# -------------------------------------------------
# Tree Statistics
# -------------------------------------------------

def statistics(

    stats

):

    table = Table(

        title="📊 Tree Statistics",

        box=box.ROUNDED,

        header_style="bold cyan"

    )

    table.add_column(

        "Metric"

    )

    table.add_column(

        "Value"

    )

    for key, value in stats.items():

        table.add_row(

            key,

            str(value)

        )

    console.print(

        table

    )


# -------------------------------------------------
# Traversal
# -------------------------------------------------

def traversal(

    values

):

    console.print(

        Panel.fit(

            " ➜ ".join(

                map(str, values)

            ),

            title="🌿 In-Order Traversal",

            border_style="green"

        )

    )


# -------------------------------------------------
# Success
# -------------------------------------------------

def success(

    message

):

    console.print(

        Panel.fit(

            f"[bold green]"

            f"✅ {message}"

            f"[/bold green]",

            border_style="green"

        )

    )


# -------------------------------------------------
# Error
# -------------------------------------------------

def error(

    message

):

    console.print(

        Panel.fit(

            f"[bold red]"

            f"❌ {message}"

            f"[/bold red]",

            border_style="red"

        )

    )


# -------------------------------------------------
# Pause
# -------------------------------------------------

def pause():

    Prompt.ask(

        "\nPress Enter to continue"

    )


# -------------------------------------------------
# Goodbye
# -------------------------------------------------

def goodbye():

    console.print()

    console.print(

        Panel.fit(

            "[bold green]"

            "Thank you for using\n"

            "BPlusTree!"

            "[/bold green]\n\n"

            "Efficient Indexing. Faster Searches. 🚀",

            border_style="green"

        )

    )
    