import asyncio

from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama

from audit_common import *

EMBED_MODEL = "nomic-embed-text"
_retriever = None


def _get_retriever():
    global _retriever
    if _retriever is None:  # l'index est construit une seule fois (hors mesure : voir bench.py)
        Settings.embed_model = OllamaEmbedding(model_name=EMBED_MODEL, base_url=BASE_URL)
        docs = SimpleDirectoryReader(str(ROOT / "corpus")).load_data()
        _retriever = VectorStoreIndex.from_documents(docs).as_retriever(similarity_top_k=2)
    return _retriever


def chercher_bonne_pratique(question_audit: str) -> str:
    """Cherche la fiche de bonne pratique qui correspond à une erreur.

    Args:
        question_audit: description courte de l'erreur, par exemple « telnet autorisé »
    """
    RAG_CALLS.append(question_audit)
    return "\n\n".join(n.get_content() for n in _get_retriever().retrieve(question_audit))


async def _run(nom_fichier: str) -> str:
    _get_retriever()
    llm = Ollama(model=MODEL, base_url=BASE_URL, temperature=0, context_window=NUM_CTX,
                 request_timeout=TIMEOUT, thinking=False, additional_kwargs={"seed": 42})
    agent = FunctionAgent(tools=[decouper_regles, chercher_bonne_pratique], llm=llm,
                          system_prompt=SYSTEM_RAG)
    return str(await agent.run(question(nom_fichier), max_iterations=12))


def run(nom_fichier: str) -> str:
    return asyncio.run(_run(nom_fichier))
