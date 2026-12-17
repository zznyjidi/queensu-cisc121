import gradio as gr
from render import generator
from state import sort

if __name__ == "__main__":
    with gr.Blocks() as app:
        with gr.Sidebar():
            stop_name = gr.Textbox(label="Stop Name")
            crowd_count = gr.Number(label="Crowd Count")
            add_button = gr.Button("Add")

        stops = [sort.stop("Z", 325), sort.stop("C", 799)]
        pivot = sort.stop("D", 600)
        node = sort.stop_list_tree_node(stops)
        sort.step_quick_sort_split(node, pivot)

        elements, links = generator.unpack_tree(node, pivot)
        graph_code = ["```mermaid", "block", "columns 1"]
        names = {}
        for e in elements:
            graph_code += generator.to_mermaid_elements(e, names), generator.to_mermaid_elements([], names)
        graph_code.append(generator.to_mermaid_links(links, names))
        graph_code.append("```")

        code = "\n".join(graph_code)
        gr.Markdown(code)
        print(code)
    app.launch()
