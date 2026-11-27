from buscador.indexador import tokenizar, buscar


def test_tokenizar():
    assert tokenizar("Hola, Mundo!") == ["hola", "mundo"]


def test_buscar_interseccion():
    indice = {"hash": {"a.txt", "b.txt"}, "heap": {"b.txt"}}
    assert buscar(indice, "hash heap") == {"b.txt"}