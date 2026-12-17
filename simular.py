"""Conferência local das funções. Cada execução começa com uma cópia nova."""

from copy import deepcopy

from dados import faixas
from radio import localizar, minutos_restantes, registrar


def mostrar_total(lista, esperado):
    try:
        print(f"  Minutos: esperado {esperado} | obtido {minutos_restantes(lista)!r}")
    except Exception as falha:
        print("  Falha no cálculo:", type(falha).__name__, falha)


if __name__ == "__main__":
    print("Busca por código. Confira o dicionário completo em dados.py.")
    for codigo in ("D8", "B2", "Z9"):
        try:
            print(codigo, "->", localizar(deepcopy(faixas), codigo))
        except Exception as falha:
            print("Falha na busca:", type(falha).__name__, falha)

    print("\nProgramação inicial")
    lista = deepcopy(faixas)
    mostrar_total(lista, 9)
    for texto, aviso, minutos in [
        (" d8 ", "ok", 7),
        ("D8", "repetida", 7),
        ("Z9", "inexistente", 7),
        ("   ", "vazio", 7),
        ("C5", "ok", 3),
        ("A7", "ok", 0),
    ]:
        print(f"\nEnvio {texto!r}")
        try:
            recebido = registrar(lista, texto)
            print(f"  Aviso: esperado {aviso!r} | obtido {recebido!r}")
        except Exception as falha:
            print("  Falha no registro:", type(falha).__name__, falha)
        mostrar_total(lista, minutos)
        print("  Dados após o envio:", lista)

    print("\nA simulação não testa a rota. Confira também no navegador.")
