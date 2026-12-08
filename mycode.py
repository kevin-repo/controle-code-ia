# mycode.py — version initiale (contient des défauts à trouver)


def division(a: float, b: float) -> float:
    """Divise a par b et retourne le résultat.

    Args:
        a (float): Le numérateur.
        b (float): Le dénominateur.

    Returns:
        float: Le résultat de la division.

    Raises:
        ValueError: Si b est égal à 0.
    """
    if b == 0:
        raise ValueError("La division par zéro n'est pas autorisée.")
    return a // b


def factorielle(n: int) -> int:
    """Calcule la factorielle de n de manière récursive.

    Args:
        n (int): Un entier positif ou nul.

    Returns:
        int: La factorielle de n.

    Raises:
        ValueError: Si n est un entier négatif.
    """
    if n < 0:
        raise ValueError("La factorielle n'est définie que pour les entiers positifs ou nuls.")
    if n in (0, 1):
        return 1
    return n * factorielle(n - 1)
