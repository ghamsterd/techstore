#punto de entrada
from pathlib import Path

import flet as ft

from frontend.tienda import mostrar_tienda


if __name__ == "__main__":
    ft.run(
        mostrar_tienda,
        view=ft.AppView.WEB_BROWSER,
        assets_dir=str(Path(__file__).resolve().parent / "assets"),
    )
