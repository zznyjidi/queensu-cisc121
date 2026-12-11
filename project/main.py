import gradio as gr

css = """
/* 1. Outer row handles the horizontal scrollbar */
.outer-scroll-row {
    display: flex !important;
    flex-wrap: nowrap !important;
    overflow-x: auto !important;
}

/* 2. Inner panel shrinks to fit its items and never wraps */
.panel-fit {
    display: flex !important;
    flex-wrap: nowrap !important;
    width: fit-content !important;
    flex: 0 0 auto !important;
}

/* 3. Remove scroll/width limits on Gradio's internal .form wrapper */
.panel-fit > .form {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    width: max-content !important;
    overflow: visible !important;
}

/* 4. Keep each Textbox at its exact size */
.panel-fit .block {
    flex: 0 0 auto !important;
    width: 80px !important;
    min-width: 80px !important;
}
"""

with gr.Blocks(css=css) as app:
    with gr.Sidebar():
        stop_name = gr.Textbox(label="Stop Name")
        crowd_count = gr.Number(label="Crowd Count")
        add_button = gr.Button("Add")
    with gr.Row(elem_classes=["outer-scroll-row"]):
        for _ in [1, 2, 3, 4, 5, 6]:
            with gr.Row(
                variant="panel", equal_height=False, elem_classes=["panel-fit"]
            ):
                for n, name in [(325, "Z"), (799, "C")]:
                    gr.Textbox(
                        str(n),
                        label=name,
                        min_width=80,
                        scale=0,
                    )

app.launch()
