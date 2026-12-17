import itertools
from dataclasses import dataclass, field

import gradio as gr


@dataclass(order=True)
class stop:
    name: str = field(compare=False)
    crowd_count: int


@dataclass
class stop_list_tree_node:
    l: list[stop]
    sub_node: list = field(default_factory=list)


def render_row(l: list[list[stop]]):
    with gr.Row(elem_classes=["row-strip"]):
        for r in l:
            with gr.Row(
                variant="panel", equal_height=False, elem_classes=["group-panel"]
            ):
                for s in r:
                    gr.Textbox(str(s.crowd_count), label=s.name, min_width=60, scale=0)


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


if __name__ == "__main__":
    with gr.Blocks() as app:
        with gr.Sidebar():
            stop_name = gr.Textbox(label="Stop Name")
            crowd_count = gr.Number(label="Crowd Count")
            add_button = gr.Button("Add")
        with gr.Column(elem_classes=["column-scroll"]):
            lst = [stop("Z", 325), stop("C", 799), stop("ZC", 325799)]
            render_row([lst])
    app.launch(css_paths=["style.css"])
