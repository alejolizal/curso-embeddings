"""Demo: genera embeddings con Jina AI.

Ejecutar con:
    ./run.sh
"""

from jina_client import JinaEmbeddingClient

TEXTOS = [
    "¿Qué es un embedding y para qué sirve?",
    "ChromaDB es una base de datos vectorial.",
]


def main():
    cliente = JinaEmbeddingClient(model_name="jina-embeddings-v3")
    embeddings = cliente.embed(TEXTOS)

    for texto, vector in zip(TEXTOS, embeddings):
        print(f"Texto: {texto}")
        print(f"  Dimensiones: {len(vector)}")
        print(f"  Primeros valores: {vector[:5]}")
        print()


if __name__ == "__main__":
    main()
