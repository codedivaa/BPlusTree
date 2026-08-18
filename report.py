# =====================================================
# report.py
# =====================================================

import json


class ReportGenerator:

    # -------------------------------------------------
    # Initialize
    # -------------------------------------------------

    def __init__(

        self,

        tree,

        algorithms

    ):

        self.tree = tree

        self.algorithms = algorithms

# -------------------------------------------------
# Summary
# -------------------------------------------------

    def summary(

        self

    ):

        stats = self.tree.statistics()

        stats["Valid Tree"] = self.algorithms.validate()

        return stats

# -------------------------------------------------
# Traversal
# -------------------------------------------------

    def traversal(

        self

    ):

        return self.tree.traverse()

# -------------------------------------------------
# Export JSON
# -------------------------------------------------

    def export_json(

        self,

        filename="bplustree_report.json"

    ):

        data = {

            "summary": self.summary(),

            "traversal": self.traversal()

        }

        with open(

            filename,

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                data,

                file,

                indent=4

            )
# -------------------------------------------------
# Export TXT
# -------------------------------------------------

    def export_text(

        self,

        filename="bplustree_report.txt"

    ):

        with open(

            filename,

            "w",

            encoding="utf-8"

        ) as file:

            file.write(

                "BPlusTree Report\n"

            )

            file.write(

                "=" * 60 + "\n\n"

            )

            file.write(

                "Summary\n"

            )

            file.write(

                "-" * 30 + "\n"

            )

            for key, value in self.summary().items():

                file.write(

                    f"{key}: {value}\n"

                )

            file.write(

                "\nTraversal\n"

            )

            file.write(

                "-" * 30 + "\n"

            )

            file.write(

                ", ".join(

                    map(

                        str,

                        self.traversal()

                    )

                )

            )

            file.write(

                "\n\nPerformance\n"

            )

            file.write(

                "-" * 30 + "\n"

            )

            file.write(

                "Insertion Benchmark: Available via algorithms.py\n"

            )

            file.write(

                "Search Benchmark: Available via algorithms.py\n"

            )


# -------------------------------------------------
# Export Markdown
# -------------------------------------------------

    def export_markdown(

        self,

        filename="bplustree_report.md"

    ):

        with open(

            filename,

            "w",

            encoding="utf-8"

        ) as file:

            file.write(

                "# BPlusTree Report\n\n"

            )

            file.write(

                "## Summary\n\n"

            )

            for key, value in self.summary().items():

                file.write(

                    f"- **{key}:** {value}\n"

                )

            file.write(

                "\n## In-Order Traversal\n\n"

            )

            file.write(

                ", ".join(

                    map(

                        str,

                        self.traversal()

                    )

                )

            )

            file.write(

                "\n\n## Performance\n\n"

            )

            file.write(

                "- Insert Benchmark: Available through algorithms.py\n"

            )

            file.write(

                "- Search Benchmark: Available through algorithms.py\n"

            )

            file.write(

                "\n## Validation\n\n"

            )

            if self.algorithms.validate():

                file.write(

                    "**✅ Tree structure is valid.**\n"

                )

            else:

                file.write(

                    "**❌ Tree validation failed.**\n"

                )