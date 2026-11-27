from buscador.indexador import construir_indice, buscar_top

indice, n_docs = construir_indice("docs_ejemplo")
while True:
    consulta = input("Buscar (vacío para salir): ")
    if not consulta:
        break
    resultados = buscar_top(indice, n_docs, consulta)
    for puntuacion, doc in resultados:
        print(f"{puntuacion:.2f}  {doc}")
    if not resultados:
        print("Sin resultados")