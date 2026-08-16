"""Cliente básico para generar embeddings con Jina AI a través de ChromaDB.

La API key se toma de la variable de entorno EMBEDDING_API_KEY
(la shell run.sh la carga desde .env antes de ejecutar la app).
"""

import os

from chromadb.utils.embedding_functions import JinaEmbeddingFunction


class JinaEmbeddingClient:
    """Wrapper mínimo sobre JinaEmbeddingFunction de ChromaDB."""

    def __init__(self, model_name: str = "jina-embeddings-v3"):
        if not os.environ.get("EMBEDDING_API_KEY"):
            raise RuntimeError(
                "EMBEDDING_API_KEY no está definida. "
                "Ejecuta la app con ./run.sh (carga las variables de .env)."
            )
        self.model_name = model_name
        self._ef = JinaEmbeddingFunction(
            api_key_env_var="EMBEDDING_API_KEY",
            model_name=model_name,
        )

    def embed(self, texts: list[str]):
        """Genera embeddings para una lista de textos usando la API de Jina."""
        if isinstance(texts, str):
            texts = [texts]
        return self._ef(input=texts)
