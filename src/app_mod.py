import ast
def find_async_global_writes(code: str) -> list[str]:
    tree = ast.parse(code)
    flagged = []
    for node in ast.walk(tree):
        if isinstance(node, ast.AsyncFunctionDef):
            for inner in ast.walk(node):
                if isinstance(inner, ast.Global):
                    flagged.extend(inner.names)
    return sorted(set(flagged))
