import chromadb

from documentos import imprimir_resultados, obtener_documentos_banco_andino


def main():
    client = chromadb.Client()
    collection = client.get_or_create_collection(
        name="banco_andino_politicas_credito",
        metadata={"tema": "politicas_credito", "idioma": "es", "hnsw:space": "cosine"},
    )

    documentos = obtener_documentos_banco_andino()
    ids = [doc["id"] for doc in documentos]
    texts = [doc["texto"] for doc in documentos]

    collection.add(ids=ids, documents=texts)
    print("✅ Documentos añadidos a la colección")
    print("Total de documentos en la colección:", collection.count())

    datos = collection.peek()
    print(datos["ids"])

    resultados = collection.query(
        query_texts=["crédito para comprar una casa"],
        n_results=3,
    )
    imprimir_resultados(resultados, titulo="Búsqueda: crédito para vivienda")

    resultados = collection.query(
        query_texts=[
            "¿Cuál es el porcentaje máximo del ingreso que puede destinarse a la cuota mensual?"
        ],
        n_results=3,
    )

    imprimir_resultados(
        resultados,
        titulo="¿Cuál es el porcentaje máximo del ingreso que puede destinarse a la cuota mensual?",
    )

    resultados = collection.query(
        query_texts=["(6A) Consulta relacionada — Cuota máxima vs. ingreso"],
        n_results=3,
    )

    imprimir_resultados(
        resultados, titulo="(6A) Consulta relacionada — Cuota máxima vs. ingreso"
    )

    resultados = collection.query(
        query_texts=[
            "¿Cuántas unidades de zapatillas vendimos en la tienda el mes pasado?"
        ],
        n_results=3,
    )

    imprimir_resultados(
        resultados,
        titulo="¿Cuántas unidades de zapatillas vendimos en la tienda el mes pasado?",
    )


if __name__ == "__main__":
    main()
