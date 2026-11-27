from buscador.indexador import tokenizar, buscar_top


def test_tokenizar():
    assert tokenizar("Hola, Mundo!") == ["hola", "mundo"]


def test_documento_con_mas_apariciones_va_primero():
    indice = {"hash": {"a.txt": 1, "b.txt": 5}}
    resultados = buscar_top(indice, n_docs=2, consulta="hash")
    assert resultados[0][1] == "b.txt"


def test_palabra_rara_pesa_mas_que_comun():
    indice = {
        "de": {"a.txt": 1, "b.txt": 1},
        "heap": {"b.txt": 1},
    }
    resultados = buscar_top(indice, n_docs=2, consulta="de heap")
    assert resultados[0][1] == "b.txt"