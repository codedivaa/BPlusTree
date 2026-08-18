# =====================================================
# algorithms.py
# =====================================================

import time


class BPlusTreeAlgorithms:

    # -------------------------------------------------
    # Initialize
    # -------------------------------------------------

    def __init__(

        self,

        tree

    ):

        self.tree = tree

# -------------------------------------------------
# Bulk Insert
# -------------------------------------------------

    def bulk_insert(

        self,

        keys

    ):

        for key in keys:

            self.tree.insert(

                key

            )

# -------------------------------------------------
# Bulk Search
# -------------------------------------------------

    def bulk_search(

        self,

        keys

    ):

        results = {}

        for key in keys:

            results[key] = self.tree.search(

                key

            )

        return results

# -------------------------------------------------
# Delete (Simplified)
# -------------------------------------------------

    def delete(

        self,

        key

    ):

        values = self.tree.traverse()

        if key not in values:

            return False

        values.remove(

            key

        )

        self.tree.root = type(

            self.tree.root

        )()

        for value in values:

            self.tree.insert(

                value

            )

        return True

# -------------------------------------------------
# Validate Tree
# -------------------------------------------------

    def validate(

        self

    ):

        values = self.tree.traverse()

        return values == sorted(values)

# -------------------------------------------------
# Insert Benchmark
# -------------------------------------------------

    def benchmark_insert(

        self,

        keys

    ):

        start = time.perf_counter()

        self.bulk_insert(

            keys

        )

        end = time.perf_counter()

        return end - start

# -------------------------------------------------
# Search Benchmark
# -------------------------------------------------

    def benchmark_search(

        self,

        keys

    ):

        start = time.perf_counter()

        self.bulk_search(

            keys

        )

        end = time.perf_counter()

        return end - start

# -------------------------------------------------
# Tree Summary
# -------------------------------------------------

    def summary(

        self

    ):

        stats = self.tree.statistics()

        stats["Valid"] = self.validate()

        return stats