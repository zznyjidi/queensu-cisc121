import itertools
from dataclasses import dataclass, field


@dataclass(order=True)
class stop:
    name: str = field(compare=False)
    crowd_count: int


@dataclass
class stop_list_tree_node:
    l: list[stop]
    sub_node: list = field(default_factory=list)


def step_quick_sort_split(node: stop_list_tree_node, pivot: stop | None = None):
    if len(node.l) < 2:
        return
    if pivot is None:
        pivot = node.l[-1]
    left, right = [], []
    for i in node.l:
        if i.name == pivot.name:
            continue
        if i > pivot:
            left.append(i)
        else:
            right.append(i)
    node.sub_node = [left, [pivot], right]


def step_quick_sort_merge(node: stop_list_tree_node):
    node.l = list(itertools.chain.from_iterable(node.sub_node))
    node.sub_node = []
