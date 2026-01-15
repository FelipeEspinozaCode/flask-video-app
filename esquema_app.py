import ast

ARCHIVO = "app.py"

with open(ARCHIVO, "r", encoding="utf-8") as f:
    tree = ast.parse(f.read(), filename=ARCHIVO)

print(f"\n=== Esquema de {ARCHIVO} ===\n")

# Importaciones
print(">>> IMPORTACIONES:")
for node in tree.body:
    if isinstance(node, ast.Import):
        for n in node.names:
            print(f"import {n.name}")
    elif isinstance(node, ast.ImportFrom):
        print(f"from {node.module} import {[n.name for n in node.names]}")

# Blueprints registrados
print("\n>>> BLUEPRINTS REGISTRADOS:")
for node in tree.body:
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
        func = node.value.func
        if isinstance(func, ast.Attribute) and func.attr == "register_blueprint":
            bp = node.value.args[0]
            if isinstance(bp, ast.Name):
                print(f"- {bp.id}")
            else:
                print(f"- Blueprint desconocido: {ast.dump(bp)}")
