import gradio as gr


def render_row(l: list[list]):
    with gr.Row(elem_classes=["row-strip"]):
        for r in l:
            with gr.Row(
                variant="panel", equal_height=False, elem_classes=["group-panel"]
            ):
                for n, name in r:
                    gr.Textbox(str(n), label=name, min_width=60, scale=0)


with gr.Blocks() as app:
    with gr.Sidebar():
        stop_name = gr.Textbox(label="Stop Name")
        crowd_count = gr.Number(label="Crowd Count")
        add_button = gr.Button("Add")
    with gr.Column(elem_classes=["column-scroll"]):
        render_row([[(325799, "ZC")]] * 3)
        render_row([[(325, "Z"), (799, "C")]] * 3)

app.launch(css_paths=["style.css"])
