from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(order=True)
class stop:
    name: str = field(compare=False)
    crowd_count: int


@dataclass
class stop_list_tree_node:
    l: list[stop]
    sub_node: list[stop_list_tree_node] = field(default_factory=list)


def step_quick_sort_split(node: stop_list_tree_node, pivot: stop | None = None) -> stop_list_tree_node:
    if len(node.l) < 2 and pivot is None:
        return node
    if pivot is None:
        pivot = node.l[len(node.l) // 2]
    left, right = [], []
    for i in node.l:
        if i.name == pivot.name:
            continue
        if i > pivot:
            left.append(i)
        else:
            right.append(i)
    node.sub_node = [
        stop_list_tree_node(left),
        stop_list_tree_node([pivot]),
        stop_list_tree_node(right),
    ]
    return node


def step_quick_sort_merge(node: stop_list_tree_node) -> stop_list_tree_node:
    if not node.sub_node:
        return node
    node.l = [stop for n in node.sub_node for stop in n.l]
    node.sub_node = []
    return node
