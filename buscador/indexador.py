import re
from pathlib import Path


def tokenizar(texto: str) -> list[str]:
    """Pasa a minúsculas y devuelve la lista de palabras."""
    return re.findall(r"\w+", texto.lower())


def construir_indice(carpeta: str) -> dict[str, set[str]]:
    """Devuelve {palabra: {documentos donde aparece}}."""
    indice: dict[str, set[str]] = {}
    for ruta in Path(carpeta).glob("*.txt"):
        texto = ruta.read_text(encoding="utf-8")
        for palabra in tokenizar(texto):
            indice.setdefault(palabra, set()).add(ruta.name)
    return indice


def buscar(indice: dict[str, set[str]], consulta: str) -> set[str]:
    """Documentos que contienen TODAS las palabras de la consulta."""
    palabras = tokenizar(consulta)
    if not palabras:
        return set()
    resultados = set(indice.get(palabras[0], set()))
    for palabra in palabras[1:]:
        resultados &= indice.get(palabra, set())
    return resultados
    