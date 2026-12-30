"""Entrada compatible para la herramienta ubicada junto a su documentación."""
from pathlib import Path
from runpy import run_path

if __name__ == "__main__":
    run_path(str(Path(__file__).resolve().parent / "quimica/medicion/cazos-y-cucharas-medidoras/combinar-medidas.py"), run_name="__main__")
