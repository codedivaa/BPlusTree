# =====================================================
# tree.py
# =====================================================

from models import Node


class BPlusTree:

    # -------------------------------------------------
    # Initialize
    # -------------------------------------------------

    def __init__(

        self,

        order=4

    ):

        self.order = order

        self.root = Node()

# -------------------------------------------------
# Search
# -------------------------------------------------

    def search(

        self,

        key,

        node=None

    ):

        if node is None:

            node = self.root

        if node.leaf:

            return key in node.keys

        index = 0

        while (

            index < len(node.keys)

            and key >= node.keys[index]

        ):

            index += 1

        return self.search(

            key,

            node.children[index]

        )

# -------------------------------------------------
# Insert
# -------------------------------------------------

    def insert(

        self,

        key

    ):

        root = self.root

        if len(root.keys) == self.order - 1:

            new_root = Node(

                leaf=False

            )

            new_root.children.append(

                root

            )

            self.split_child(

                new_root,

                0

            )

            self.root = new_root

        self.insert_non_full(

            self.root,

            key

        )
# -------------------------------------------------
# Insert Into Non-Full Node
# -------------------------------------------------

    def insert_non_full(

        self,

        node,

        key

    ):

        if node.leaf:

            node.keys.append(

                key

            )

            node.keys.sort()

            return

        index = len(node.keys) - 1

        while index >= 0 and key < node.keys[index]:

            index -= 1

        index += 1

        child = node.children[index]

        if len(child.keys) == self.order - 1:

            self.split_child(

                node,

                index

            )

            if key >= node.keys[index]:

                index += 1

        self.insert_non_full(

            node.children[index],

            key

        )

# -------------------------------------------------
# Split Child
# -------------------------------------------------

    def split_child(

        self,

        parent,

        index

    ):

        child = parent.children[index]

        new_node = Node(

            leaf=child.leaf

        )

        middle = self.order // 2

        if child.leaf:

            new_node.keys = child.keys[middle:]

            child.keys = child.keys[:middle]

            new_node.next_leaf = child.next_leaf

            child.next_leaf = new_node

            parent.keys.insert(

                index,

                new_node.keys[0]

            )

        else:

            promoted = child.keys[middle]

            new_node.keys = child.keys[middle + 1:]

            child.keys = child.keys[:middle]

            new_node.children = child.children[middle + 1:]

            child.children = child.children[:middle + 1]

            parent.keys.insert(

                index,

                promoted

            )

        parent.children.insert(

            index + 1,

            new_node

        )
# -------------------------------------------------
# Range Search
# -------------------------------------------------

    def range_search(

        self,

        start,

        end

    ):

        node = self.root

        while not node.leaf:

            index = 0

            while (

                index < len(node.keys)

                and start >= node.keys[index]

            ):

                index += 1

            node = node.children[index]

        result = []

        while node:

            for key in node.keys:

                if start <= key <= end:

                    result.append(key)

                elif key > end:

                    return result

            node = node.next_leaf

        return result

# -------------------------------------------------
# Traverse
# -------------------------------------------------

    def traverse(

        self,

        node=None,

        values=None

    ):

        if values is None:

            values = []

        if node is None:

            node = self.root

        if node.leaf:

            values.extend(

                node.keys

            )

            return values

        for child in node.children:

            self.traverse(

                child,

                values

            )

        return values

# -------------------------------------------------
# Tree Height
# -------------------------------------------------

    def height(

        self,

        node=None

    ):

        if node is None:

            node = self.root

        height = 0

        while not node.leaf:

            height += 1

            node = node.children[0]

        return height + 1

# -------------------------------------------------
# Count Nodes
# -------------------------------------------------

    def count_nodes(

        self,

        node=None

    ):

        if node is None:

            node = self.root

        total = 1

        if node.leaf:

            return total

        for child in node.children:

            total += self.count_nodes(

                child

            )

        return total

# -------------------------------------------------
# Count Leaf Nodes
# -------------------------------------------------

    def count_leaf_nodes(

        self,

        node=None

    ):

        if node is None:

            node = self.root

        if node.leaf:

            return 1

        total = 0

        for child in node.children:

            total += self.count_leaf_nodes(

                child

            )

        return total

# -------------------------------------------------
# Count Internal Nodes
# -------------------------------------------------

    def count_internal_nodes(

        self,

        node=None

    ):

        if node is None:

            node = self.root

        if node.leaf:

            return 0

        total = 1

        for child in node.children:

            total += self.count_internal_nodes(

                child

            )

        return total

# -------------------------------------------------
# Statistics
# -------------------------------------------------

    def statistics(

        self

    ):

        return {

            "Order": self.order,

            "Height": self.height(),

            "Total Nodes": self.count_nodes(),

            "Leaf Nodes": self.count_leaf_nodes(),

            "Internal Nodes": self.count_internal_nodes(),

            "Keys": len(

                self.traverse()

            )

        }