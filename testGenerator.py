import requests

MODEL = "deepseek-r1:8b"

def query_deepseek(prompt):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=payload)
    response.raise_for_status()
    return response.json().get("response", "")

def generar_tests(codigo, lenguaje="python", framework="pytest"):
    prompt = f"""
Eres un experto en programación y testing.
Genera tests unitarios usando el framework {framework} para el siguiente código en {lenguaje}.
Asegúrate de cubrir casos normales, bordes y errores.
No incluyas explicaciones, solo el código de los tests.

Código:
{codigo}
"""
    return query_deepseek(prompt)

if __name__ == "__main__":
    print("=== Generador de Tests Unitarios con DeepSeek ===")
    lenguaje = input("Lenguaje (ej. python, java, javascript): ").strip()
    framework = input("Framework de testing (ej. pytest, junit, jest): ").strip()
    
    print("\nPega el código de la función/clase (finaliza con una línea vacía):")
    lineas = []
    while True:
        linea = input()
        if linea.strip() == "":
            break
        lineas.append(linea)
    codigo = "\n".join(lineas)

    print("\n--- Tests Generados ---\n")
    print(generar_tests(codigo, lenguaje, framework))
