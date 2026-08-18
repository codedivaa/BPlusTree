# =====================================================
# main.py
# =====================================================

from tree import BPlusTree
from algorithms import BPlusTreeAlgorithms
from visualizer import TreeVisualizer
from report import ReportGenerator
import ui


class BPlusTreeApp:

    # -------------------------------------------------
    # Initialize
    # -------------------------------------------------

    def __init__(self):

        self.tree = BPlusTree(order=4)

        self.algorithms = BPlusTreeAlgorithms(self.tree)

        self.visualizer = TreeVisualizer()

    # -------------------------------------------------
    # Run
    # -------------------------------------------------

    def run(self):

        ui.welcome()

        try:

            keys = ui.insert_keys()

            self.algorithms.bulk_insert(keys)

            self.visualizer.display(
                self.tree.root
            )

            self.visualizer.leaf_chain(
                self.tree.root
            )

            search = ui.search_key()

            ui.search_result(
                search,
                self.tree.search(search)
            )

            start, end = ui.range_search()

            result = self.tree.range_search(
                start,
                end
            )

            ui.range_result(result)

            ui.traversal(
                self.tree.traverse()
            )

            stats = self.algorithms.summary()

            ui.statistics(stats)

            report = ReportGenerator(
                self.tree,
                self.algorithms
            )

            report.export_json()

            report.export_text()

            report.export_markdown()

            ui.success(
                "Reports exported successfully."
            )

        except Exception as error:

            ui.error(str(error))

        ui.pause()

        ui.goodbye()


# =====================================================
# Entry Point
# =====================================================

def main():

    app = BPlusTreeApp()

    app.run()


if __name__ == "__main__":

    main()