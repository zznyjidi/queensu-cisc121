from state.sort import stop


def stop_node(name: str, stop: stop) -> str:
    return f'{name}["<b>{stop.name}</b><br>{stop.crowd_count}"]'


def block(name: str, element: list[str]) -> str:
    return f"block:{name} {' '.join(element)} end\n"


def link(name1: str, name2: str) -> str:
    return f"{name1} --> {name2}"


def hide_boarder(name: str) -> str:
    return f"style {name} fill:none,stroke:none"
