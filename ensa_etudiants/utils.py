import os
import subprocess


def clear_screen():
    
    command = 'cls' if os.name == 'nt' else 'clear'
    subprocess.run(command, shell=True, check=True)


def saisir_int(message: str, min_val: int = None, max_val: int = None) -> int:

    while True:
        try:
            val = int(input(message))
            if min_val is not None and val < min_val:
                print(f"   valeur trop petite minimum autorise : {min_val}")
                continue
            if max_val is not None and val > max_val:
                print(f"  valeur trop grande maximum autorise  {max_val}")
                continue
            return val
        except ValueError:
            print("  Entree invalide veuillez saisir un nombre entier")


def saisir_float(message: str, min_val: float = None, max_val: float = None) -> float:

    while True:
        try:
            val = float(input(message))
            if min_val is not None and val < min_val:
                print(f"  valeur trop petite minimum autorise  {min_val}")
                continue
            if max_val is not None and val > max_val:
                print(f"  valeur trop grande maximum autorise  {max_val}")
                continue
            return val
        except ValueError:
            print("  Entree invalide veuillez saisir un nombre decimal")


def saisir_chaine(message: str, min_len: int = 1) -> str:

    while True:
        val = input(message).strip()
        if len(val) < min_len:
            print(f"   la saisie ne peut pas etre vide")
            continue
        return val