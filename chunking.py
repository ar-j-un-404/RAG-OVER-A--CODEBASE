import os
import ast


def chunk_python_code(code, file_path):

    tree = ast.parse(code)
    lines = code.splitlines()

    chunks = []
    top_level_nodes = []

    for node in tree.body:

        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):

            start = node.lineno - 1
            end = node.end_lineno

            chunk = {
                "text": "\n".join(lines[start:end]),
                "file": file_path,
                "start_line": node.lineno,
                "end_line": node.end_lineno
            }

            chunks.append(chunk)

        else:
            top_level_nodes.append(node)

    if top_level_nodes:

        start = top_level_nodes[0].lineno - 1
        end = top_level_nodes[-1].end_lineno

        chunk = {
            "text": "\n".join(lines[start:end]),
            "file": file_path,
            "start_line": top_level_nodes[0].lineno,
            "end_line": top_level_nodes[-1].end_lineno
        }

        chunks.append(chunk)

    return chunks