import gradio as gr
from state.sort import stop


def render_row(l: list[list[stop]]):
    with gr.Row(elem_classes=["row-strip"]):
        for r in l:
            with gr.Row(
                variant="panel", equal_height=False, elem_classes=["group-panel"]
            ):
                for s in r:
                    gr.Textbox(str(s.crowd_count), label=s.name, min_width=60, scale=0)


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
