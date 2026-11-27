import re
from pathlib import Path


def tokenizar(texto: str) -> list[str]:
    """Pasa a minúsculas y devuelve la lista de palabras."""
    return re.findall(r"\w+", texto.lower())


def construir_indice(carpeta: str) -> tuple[dict[str, dict[str, int]], int]:
    """Devuelve ({palabra: {documento: veces}}, número de documentos)."""
    indice: dict[str, dict[str, int]] = {}
    rutas = list(Path(carpeta).glob("*.txt"))
    for ruta in rutas:
        texto = ruta.read_text(encoding="utf-8")
        for palabra in tokenizar(texto):
            docs = indice.setdefault(palabra, {})
            docs[ruta.name] = docs.get(ruta.name, 0) + 1
    return indice, len(rutas)


def buscar(indice: dict[str, set[str]], consulta: str) -> set[str]:
    """Documentos que contienen TODAS las palabras de la consulta."""
    palabras = tokenizar(consulta)
    if not palabras:
        return set()
    resultados = set(indice.get(palabras[0], set()))
    for palabra in palabras[1:]:
        resultados &= indice.get(palabra, set())
    return resultados

import heapq
import math


def buscar_top(indice, n_docs: int, consulta: str, k: int = 5):
    """Devuelve los k documentos más relevantes como [(puntuación, doc)]."""
    puntuaciones: dict[str, float] = {}
    for palabra in tokenizar(consulta):
        docs = indice.get(palabra, {})
        if not docs:
            continue
        idf = math.log(n_docs / len(docs)) + 1
        for doc, veces in docs.items():
            puntuaciones[doc] = puntuaciones.get(doc, 0) + veces * idf
    return heapq.nlargest(k, ((p, d) for d, p in puntuaciones.items()))