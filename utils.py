import os
import platform


def limpar_console():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")


def exibir_cabecalho(titulo):
    print("=" * 40)
    print(f"{titulo:^40}")
    print("=" * 40)
