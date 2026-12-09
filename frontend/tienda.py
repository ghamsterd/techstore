from functools import partial

import flet as ft

from backend import (
    agregar_producto,
    consultar_catalogo,
    crear_carrito,
    quitar_producto,
    resumir_carrito,
)


FONDO = "#131313"
CARBON = "#202020"
BORDE = "#5B5B54"
TEXTO = "#F5F1E7"
LIMA = "#D7FF51"
NEGRO = "#15170D"

CATEGORIAS = ("Todos", "Computadoras", "Componentes", "Consolas", "Audio", "Monitores", "Accesorios")
DESTINO_CATALOGO = ft.ScrollKey("catalogo")
INFORMACION = {
    "Mi cuenta": "El inicio de sesión se habilitará en una etapa posterior.",
    "Contacto": "Ejemplo ficticio. El correo de atención sería soporte@techstore.example.",
    "Envíos": "Ejemplo ficticio. Las entregas en Costa Rica tardarían de 2 a 5 días hábiles.",
    "Devoluciones": "Ejemplo ficticio. Las devoluciones se aceptarían durante 15 días.",
}


def colones(monto):
    return f"₡{monto:,}".replace(",", " ")


def boton_visual(etiqueta, accion):
    return ft.Button(
        content=ft.Text(etiqueta, size=16, color=NEGRO, weight=ft.FontWeight.BOLD),
        bgcolor=LIMA,
        color=NEGRO,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=11),
            padding=ft.Padding.symmetric(horizontal=20, vertical=11),
            elevation=0,
        ),
        on_click=accion,
    )


def enlace(etiqueta, accion, tamano=16):
    return ft.TextButton(
        content=ft.Text(etiqueta, size=tamano),
        style=ft.ButtonStyle(color=TEXTO, padding=0),
        on_click=accion,
    )


def encabezado(buscador, contador, abrir_catalogo, abrir_ofertas, abrir_cuenta, abrir_carrito):
    return ft.ResponsiveRow(
        spacing=16,
        run_spacing=12,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Row(
                col={"xs": 12, "md": 7, "lg": 5},
                spacing=20,
                run_spacing=8,
                wrap=True,
                controls=[
                    ft.Text("TechStore", size=31, weight=ft.FontWeight.W_900),
                    enlace("Catálogo", abrir_catalogo),
                    enlace("Ofertas", abrir_ofertas),
                ],
            ),
            buscador,
            ft.Row(
                col={"xs": 12, "lg": 3},
                alignment=ft.MainAxisAlignment.END,
                spacing=20,
                controls=[
                    ft.TextButton(
                        content=ft.Column(
                            tight=True,
                            spacing=2,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[ft.Icon(icono, color=TEXTO), texto],
                        ),
                        style=ft.ButtonStyle(color=TEXTO, padding=0),
                        on_click=accion,
                    )
                    for icono, texto, accion in (
                        (ft.Icons.PERSON_OUTLINE, ft.Text("Mi cuenta", size=14), abrir_cuenta),
                        (ft.Icons.SHOPPING_CART_OUTLINED, contador, abrir_carrito),
                    )
                ],
            ),
        ],
    )


def banner(abrir_catalogo):
    return ft.Container(
        bgcolor="#1C1C1C",
        border=ft.Border.all(1, "#343432"),
        border_radius=17,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.ResponsiveRow(
            spacing=0,
            run_spacing=0,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    col={"xs": 12, "md": 5},
                    padding=ft.Padding.symmetric(horizontal=26, vertical=34),
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            ft.Text("Mejora tu\nsetup.", size=56, weight=ft.FontWeight.W_900),
                            ft.Text("Tecnología para trabajar, jugar y crear.", size=17),
                            ft.Row(wrap=True, controls=[boton_visual("Explorar catálogo", abrir_catalogo)]),
                        ],
                    ),
                ),
                ft.Image(
                    col={"xs": 12, "md": 7},
                    src="images/banner-laptop.png",
                    height=380,
                    fit=ft.BoxFit.COVER,
                    semantics_label="Laptop con pantalla verde sobre piedra oscura",
                ),
            ],
        ),
    )


def tarjeta_producto(producto, agregar):
    precio = ft.Text(colones(producto.precio), size=24, weight=ft.FontWeight.W_800)
    etiqueta_oferta = ft.Text("Oferta", size=13, color=LIMA, visible=producto.oferta)
    return ft.Container(
        col={"xs": 12, "sm": 6, "lg": 3},
        bgcolor=CARBON,
        border=ft.Border.all(1, BORDE),
        border_radius=14,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Column(
            spacing=0,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Image(
                    src=f"images/{producto.imagen}",
                    height=230,
                    fit=ft.BoxFit.COVER,
                    semantics_label=producto.nombre,
                ),
                ft.Container(
                    padding=14,
                    content=ft.Column(
                        spacing=8,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=[
                            ft.Text(producto.nombre, size=18, weight=ft.FontWeight.BOLD),
                            ft.Row(
                                controls=[precio, etiqueta_oferta],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            boton_visual("+ Agregar", partial(agregar, producto)),
                        ],
                    ),
                ),
            ],
        ),
    )


def estilo_categoria(activa):
    fondo = LIMA if activa else CARBON
    return ft.ButtonStyle(
        bgcolor=fondo,
        color=NEGRO if activa else TEXTO,
        side=ft.BorderSide(1, LIMA if activa else BORDE),
        shape=ft.RoundedRectangleBorder(radius=11),
        padding=ft.Padding.symmetric(horizontal=17, vertical=8),
    )


def catalogo(orden, categorias, cuadricula, aviso, titulo, cantidad_productos):
    return ft.Column(
        key=DESTINO_CATALOGO,
        spacing=16,
        controls=[
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                wrap=True,
                run_spacing=8,
                controls=[
                    ft.Column(spacing=3, controls=[titulo, cantidad_productos]),
                    orden,
                ],
            ),
            ft.Row(
                wrap=True,
                spacing=9,
                run_spacing=9,
                controls=categorias,
            ),
            aviso,
            cuadricula,
        ],
    )


def beneficios():
    return ft.Container(
        bgcolor=CARBON,
        border=ft.Border.all(1, BORDE),
        border_radius=12,
        padding=16,
        content=ft.ResponsiveRow(
            run_spacing=14,
            controls=[
                ft.Row(
                    col={"xs": 12, "md": 4},
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[ft.Icon(icono, color=LIMA, size=26), ft.Text(etiqueta, size=15)],
                )
                for icono, etiqueta in (
                    (ft.Icons.LOCAL_SHIPPING_OUTLINED, "Envíos en Costa Rica"),
                    (ft.Icons.LOCK_OUTLINE, "Pagos seguros"),
                    (ft.Icons.HEADSET_MIC_OUTLINED, "Soporte"),
                )
            ],
        ),
    )


def pie_de_pagina(mostrar_informacion):
    return ft.Column(
        spacing=14,
        controls=[
            ft.Divider(height=1, color=BORDE),
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                wrap=True,
                run_spacing=10,
                controls=[
                    ft.Text("TechStore", size=25, weight=ft.FontWeight.W_900),
                    ft.Row(
                        tight=True,
                        wrap=True,
                        spacing=16,
                        controls=[
                            enlace(etiqueta, partial(mostrar_informacion, etiqueta), tamano=14)
                            for etiqueta in ("Contacto", "Envíos", "Devoluciones")
                        ],
                    ),
                ],
            ),
        ],
    )


def mostrar_tienda(page: ft.Page):
    categoria_activa = "Todos"
    solo_ofertas = False
    carrito = crear_carrito()

    def actualizar_catalogo():
        visibles = consultar_catalogo(
            consulta=buscador.value or "",
            categoria=None if categoria_activa == "Todos" else categoria_activa,
            solo_ofertas=solo_ofertas,
            orden=orden.value or "original",
        )
        cuadricula.controls = [tarjeta_producto(producto, agregar) for producto in visibles]
        cuadricula.visible = bool(visibles)
        sin_resultados.visible = not visibles
        titulo_catalogo.value = "Ofertas" if solo_ofertas else "Catálogo"
        cantidad = len(visibles)
        unidad = "producto" if cantidad == 1 else "productos"
        cantidad_productos.value = f"{cantidad} {unidad}"
        cantidad_productos.visible = bool(visibles)
        for boton in botones_categoria:
            boton.style = estilo_categoria(boton.data == categoria_activa)

    async def aplicar_filtros(_e):
        actualizar_catalogo()

    async def seleccionar_categoria(e):
        nonlocal categoria_activa, solo_ofertas
        categoria_activa = e.control.data
        solo_ofertas = False
        actualizar_catalogo()

    async def ir_al_catalogo(ofertas, _e):
        nonlocal categoria_activa, solo_ofertas
        categoria_activa = "Todos"
        solo_ofertas = ofertas
        buscador.value = ""
        if not ofertas:
            orden.value = "original"
        actualizar_catalogo()
        page.update()
        await contenido.scroll_to(scroll_key=DESTINO_CATALOGO, duration=350)

    def actualizar_carrito():
        filas, unidades, monto_total = resumir_carrito(carrito)
        contador.value = f"Carrito ({unidades})"
        total.value = colones(monto_total)
        detalle_carrito.controls = [
            ft.Row(
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Column(
                        expand=True,
                        spacing=4,
                        controls=[
                            ft.Text(producto.nombre, weight=ft.FontWeight.BOLD),
                            ft.Text(f"Cantidad: {cantidad} · {colones(subtotal)}"),
                        ],
                    ),
                    enlace("Quitar", partial(quitar, producto), tamano=14),
                ],
            )
            for producto, cantidad, subtotal in filas
        ] or [ft.Text("Tu carrito está vacío")]

    async def agregar(producto, _e):
        agregar_producto(carrito, producto)
        actualizar_carrito()

    async def quitar(producto, _e):
        quitar_producto(carrito, producto)
        actualizar_carrito()

    async def abrir_carrito(_e):
        await page.show_end_drawer()

    async def cerrar_carrito(_e):
        await page.close_end_drawer()

    async def mostrar_informacion(titulo, _e):
        page.show_dialog(
            ft.AlertDialog(
                title=ft.Text(titulo),
                content=ft.Text(INFORMACION[titulo]),
                bgcolor=CARBON,
                scrollable=True,
                actions=[enlace("Cerrar", lambda _evento: page.pop_dialog())],
            )
        )

    buscador = ft.TextField(
        col={"xs": 12, "md": 5, "lg": 4},
        hint_text="Buscar productos",
        prefix_icon=ft.Icons.SEARCH,
        text_size=15,
        filled=True,
        bgcolor=CARBON,
        border_color=BORDE,
        focused_border_color=LIMA,
        border_radius=11,
        dense=True,
        on_change=aplicar_filtros,
    )
    orden = ft.Dropdown(
        label="Ordenar por",
        value="original",
        width=235,
        text_size=15,
        bgcolor=CARBON,
        border_color=BORDE,
        border_radius=10,
        dense=True,
        options=[
            ft.DropdownOption(key="original", text="Orden original"),
            ft.DropdownOption(key="menor", text="Precio de menor a mayor"),
            ft.DropdownOption(key="mayor", text="Precio de mayor a menor"),
        ],
        on_select=aplicar_filtros,
    )
    botones_categoria = [
        ft.TextButton(categoria, data=categoria, on_click=seleccionar_categoria)
        for categoria in CATEGORIAS
    ]
    titulo_catalogo = ft.Text(size=44, weight=ft.FontWeight.W_900)
    cantidad_productos = ft.Text(size=15, color=TEXTO)
    sin_resultados = ft.Text("No se encontraron productos", size=16)
    cuadricula = ft.ResponsiveRow(spacing=14, run_spacing=14)
    contador = ft.Text(size=14)
    detalle_carrito = ft.Column(spacing=16)
    total = ft.Text(size=20, weight=ft.FontWeight.BOLD)
    page.end_drawer = ft.NavigationDrawer(
        bgcolor=CARBON,
        controls=[
            ft.Container(
                padding=20,
                content=ft.Column(
                    spacing=18,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Text("Carrito", size=24, weight=ft.FontWeight.BOLD),
                                ft.IconButton(ft.Icons.CLOSE, tooltip="Cerrar carrito", on_click=cerrar_carrito),
                            ],
                        ),
                        detalle_carrito,
                        ft.Divider(color=BORDE),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[ft.Text("Total", size=17), total],
                        ),
                    ],
                ),
            )
        ],
    )
    abrir_catalogo = partial(ir_al_catalogo, False)
    abrir_ofertas = partial(ir_al_catalogo, True)
    abrir_cuenta = partial(mostrar_informacion, "Mi cuenta")
    contenido = ft.Column(
        spacing=25,
        scroll=ft.ScrollMode.ALWAYS,
        controls=[
            ft.Container(
                padding=ft.Padding.only(top=20),
                content=encabezado(buscador, contador, abrir_catalogo, abrir_ofertas, abrir_cuenta, abrir_carrito),
            ),
            banner(abrir_catalogo),
            catalogo(orden, botones_categoria, cuadricula, sin_resultados, titulo_catalogo, cantidad_productos),
            beneficios(),
            ft.Container(padding=ft.Padding.only(bottom=20), content=pie_de_pagina(mostrar_informacion)),
        ],
    )

    page.title = "TechStore"
    page.theme_mode = ft.ThemeMode.DARK
    page.theme = ft.Theme(color_scheme=ft.ColorScheme(on_surface=TEXTO))
    page.bgcolor = FONDO
    page.padding = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    actualizar_catalogo()
    actualizar_carrito()
    page.add(
        ft.Container(
            width=1280,
            expand=True,
            padding=ft.Padding.symmetric(horizontal=20),
            content=contenido,
        )
    )
