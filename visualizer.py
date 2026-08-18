# =====================================================
# visualizer.py
# =====================================================

from collections import deque

from rich.console import Console
from rich.tree import Tree
from rich.panel import Panel

console = Console()


class TreeVisualizer:

    # -------------------------------------------------
    # Display Tree
    # -------------------------------------------------

    def display(

        self,

        root

    ):

        if root is None:

            console.print(

                "[red]Empty Tree[/red]"

            )

            return

        tree = Tree(

            "[bold green]🌳 B+ Tree[/bold green]"

        )

        self.build_tree(

            tree,

            root

        )

        console.print(

            tree

        )

# -------------------------------------------------
# Recursive Builder
# -------------------------------------------------

    def build_tree(

        self,

        parent,

        node

    ):

        if node.leaf:

            branch = parent.add(

                f"[cyan]Leaf[/cyan] {node.keys}"

            )

        else:

            branch = parent.add(

                f"[yellow]Internal[/yellow] {node.keys}"

            )

            for child in node.children:

                self.build_tree(

                    branch,

                    child

                )

# -------------------------------------------------
# Level Order Display
# -------------------------------------------------

    def level_order(

        self,

        root

    ):

        if root is None:

            return

        queue = deque(

            [root]

        )

        level = 0

        while queue:

            size = len(

                queue

            )

            console.print(

                f"\n[bold cyan]Level {level}[/bold cyan]"

            )

            for _ in range(

                size

            ):

                node = queue.popleft()

                console.print(

                    node.keys

                )

                if not node.leaf:

                    queue.extend(

                        node.children

                    )

            level += 1

# -------------------------------------------------
# Leaf Chain
# -------------------------------------------------

    def leaf_chain(

        self,

        root

    ):

        node = root

        while not node.leaf:

            node = node.children[0]

        values = []

        while node:

            values.append(

                str(node.keys)

            )

            node = node.next_leaf

        console.print(

            Panel.fit(

                " ➜ ".join(

                    values

                ),

                title="🍃 Leaf Chain",

                border_style="green"

            )

        )

# -------------------------------------------------
# Statistics
# -------------------------------------------------

    def statistics(

        self,

        stats

    ):

        console.print(

            Panel.fit(

                "\n".join(

                    f"{key}: {value}"

                    for key, value in stats.items()

                ),

                title="📊 Tree Statistics",

                border_style="cyan"

            )

        )