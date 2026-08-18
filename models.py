# =====================================================
# models.py
# =====================================================

from dataclasses import dataclass, field


# -------------------------------------------------
# B+ Tree Node
# -------------------------------------------------

@dataclass
class Node:

    leaf: bool = True

    keys: list = field(default_factory=list)

    children: list = field(default_factory=list)

    next_leaf: "Node | None" = None


# -------------------------------------------------
# Tree Statistics
# -------------------------------------------------

@dataclass
class TreeStats:

    height: int = 0

    total_nodes: int = 0

    internal_nodes: int = 0

    leaf_nodes: int = 0

    order: int = 0