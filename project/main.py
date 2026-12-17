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


def add_operation(queue: list, p_name: str, p_count: int) -> list:
    return queue + [sort.stop(p_name, p_count)]


def add_validator(queue: list, p_name: str, p_count: int) -> tuple:
    return (gr.validate(True, ""), gr.validate(bool(p_name.strip()), "Name cannot be empty. "), gr.validate(p_count >= 0, "Crowd Count cannot be negative. "))


if __name__ == "__main__":
    with gr.Blocks() as app:
        node = gr.State(sort.stop_list_tree_node([]))
        obj_queue = gr.State([])
        obj_merge = gr.State(False)

        operation_queue = gr.State([])
        pivot = gr.State()

        with gr.Sidebar():
            stop_name = gr.Textbox(label="Stop Name")
            crowd_count = gr.Number(label="Crowd Count")
            with gr.Row():
                add_button = gr.Button("Add")
                step_button = gr.Button("Step")
            queued_operations = gr.DataFrame(label="Pending Changes", headers=["Stop Name", "Crowd Count"])

        graph = gr.Markdown("Add a Stop in Sidebar to Start")

        add_button.click(add_operation, (operation_queue, stop_name, crowd_count), operation_queue, validator=add_validator)
        gr.on([app.load, operation_queue.change], lambda l: [[lo.name, lo.crowd_count] for lo in l], operation_queue, queued_operations)
        gr.on([obj_merge.change, obj_queue.change], generator.generate_markdown, (node, pivot), graph)

    app.launch()
