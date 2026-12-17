import gradio as gr
from render import generator
from state import sort


def new(node, p_name, p_count):
    pivot = sort.stop(p_name, p_count)
    if not node.l:
        node.l.append(pivot)
        pivot = None
    else:
        sort.step_quick_sort_split(node, pivot)
    return node, pivot


if __name__ == "__main__":
    with gr.Blocks() as app:
        node = gr.State(sort.stop_list_tree_node([]))
        pivot = gr.State()

        with gr.Sidebar():
            stop_name = gr.Textbox(label="Stop Name")
            crowd_count = gr.Number(label="Crowd Count")
            add_button = gr.Button("Add")

        graph = gr.Markdown("Add a Stop in Sidebar to Start")

        add_button.click(new, (node, stop_name, crowd_count), (node, pivot)).then(generator.generate_markdown, (node, pivot), graph)

    app.launch()
