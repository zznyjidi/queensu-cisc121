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
        code = generator.generate_markdown(node, pivot)
        gr.Markdown(code)

    app.launch()
