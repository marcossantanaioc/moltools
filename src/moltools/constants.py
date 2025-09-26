"""Store constant variables for moltools."""

from typing import Final


DRUGLIKE_ATOMS: Final = ("C", "O", "N", "S", "F", "Cl", "Br", "P", "I", "B")

DRUGLIKE_ATOMS_ATOMIC_NUMBER: Final = (6, 8, 7, 16, 9, 17, 35, 15, 53, 5)

DRUGLIKE_ATOM_NUMBER: Final = dict(
  zip(DRUGLIKE_ATOMS, DRUGLIKE_ATOMS_ATOMIC_NUMBER, strict=True)
)
