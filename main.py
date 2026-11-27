from buscador.indexador import construir_indice, buscar

indice = construir_indice("docs_ejemplo")
while True:
    consulta = input("Buscar (vacío para salir): ")
    if not consulta:
        break
    print(sorted(buscar(indice, consulta)) or "Sin resultados")