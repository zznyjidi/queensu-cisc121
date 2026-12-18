import os

import gradio as gr
from render import generator
from state import sort


def add_operation(queue: list, p_name: str, p_count: int) -> list:
    return queue + [sort.stop(p_name, p_count)]


def add_validator(queue: list, p_name: str, p_count: int) -> tuple:
    return (gr.validate(True, ""), gr.validate(bool(p_name.strip()), "Name cannot be empty. "), gr.validate(p_count >= 0, "Crowd Count cannot be negative. "))


def step_operation(operation_queue: list[sort.stop], obj_queue: list[list[sort.stop_list_tree_node]], obj_merge: bool, node: sort.stop_list_tree_node, pivot: sort.stop | None):
    if obj_queue:
        if obj_merge:
            for i in obj_queue[-1]:
                sort.step_quick_sort_merge(i)
            obj_queue = obj_queue[:-1]
            obj_merge = bool(obj_queue)
        else:
            new_obj: list[sort.stop_list_tree_node] = []
            for i in obj_queue[-1]:
                sort.step_quick_sort_split(i)
                new_obj += i.sub_node
            obj_merge = all(len(obj.l) <= 1 for obj in new_obj)
            if new_obj and not obj_merge:
                obj_queue.append(new_obj)
    elif pivot:
        sort.step_quick_sort_merge(node)
        pivot = None
    elif operation_queue:
        pivot = operation_queue.pop(0)
        if not node.l:
            node.l.append(pivot)
            pivot = None
        else:
            sort.step_quick_sort_split(node, pivot)
            obj_merge = all(len(obj.l) <= 1 for obj in node.sub_node)
            if not obj_merge:
                obj_queue.append(node.sub_node)

    return operation_queue, obj_queue, obj_merge, node, pivot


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
                add_button = gr.Button("Add/Modify")
                step_button = gr.Button("Step")
            queued_operations = gr.DataFrame(label="Pending Changes", headers=["Stop Name", "Crowd Count"])

        graph = gr.Markdown("Add a Stop in Sidebar to Start")

        add_button.click(add_operation, (operation_queue, stop_name, crowd_count), operation_queue, validator=add_validator)
        step_button.click(step_operation, (operation_queue, obj_queue, obj_merge, node, pivot), (operation_queue, obj_queue, obj_merge, node, pivot)).then(generator.generate_markdown, (node, pivot), graph)
        gr.on([app.load, operation_queue.change], lambda l: [[lo.name, lo.crowd_count] for lo in l], operation_queue, queued_operations)
        gr.on([obj_merge.change, obj_queue.change], generator.generate_markdown, (node, pivot), graph)

    app.launch(server_name=os.environ.get("GRADIO_IP", "0.0.0.0"), server_port=int(os.environ.get("PORT", "7860")))
