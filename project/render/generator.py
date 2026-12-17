from __future__ import annotations

from nanoid import generate
from state.sort import stop, stop_list_tree_node

from . import mermaid

nanoID_alphabet = "1234567890ABCDEF"
nanoID_size = 10


def unpack_tree(node: stop_list_tree_node, pivot: stop | None = None) -> tuple[list, list]:
    layers: list[list[list[stop]]] = []
    links: list[tuple[list[stop], list[stop]]] = []

    next_layer = [node]
    layer = -1
    while next_layer:
        layer += 1
        layer_result: list[list[stop]] = []

        current_layer: list[stop_list_tree_node] = next_layer
        next_layer: list[stop_list_tree_node] = []

        for block in current_layer:
            layer_result.append(block.l)
            if block.sub_node:
                for n in block.sub_node:
                    next_layer.append(n)
                    links.append((block.l, n.l))

        layers.append(layer_result)

    if pivot:
        l_pivot = [pivot]
        layers[0].append(l_pivot)
        if len(layers) > 1:
            links[1] = (l_pivot, layers[1][1])

    return layers, links


def to_mermaid_elements(element: list | stop, names: dict[int, str]) -> str:
    element_nanoID = generate(nanoID_alphabet, nanoID_size)
    names[id(element)] = element_nanoID

    if isinstance(element, stop):
        return mermaid.stop_node(element_nanoID, element)
    if isinstance(element, list):
        if not element:
            return "space"
        return mermaid.block(element_nanoID, [to_mermaid_elements(e, names) for e in element])


def to_mermaid_links(links: list[tuple], names: dict[int, str]) -> str:
    return "\n".join([mermaid.link(names[id(e1)], names[id(e2)]) for e1, e2 in links if e2])


def generate_markdown(node: stop_list_tree_node, pivot: stop | None = None) -> str:
    elements, links = unpack_tree(node, pivot)
    graph_code = ["```mermaid", "block", "columns 1"]

    names = {}
    for e in elements:
        graph_code += to_mermaid_elements(e, names), to_mermaid_elements([], names)
    graph_code.append(to_mermaid_links(links, names))
    graph_code.append("```")

    return "\n".join(graph_code)
