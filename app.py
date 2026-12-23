"""Proyecto mínimo para probar el pipeline de Nucolab."""

import idna


def normalize(domain: str) -> str:
    return idna.encode(domain).decode("ascii")
