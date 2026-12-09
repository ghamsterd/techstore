from collections.abc import Iterable

from database import Producto, obtener_productos


Carrito = dict[Producto, int]


def buscar_productos(productos: Iterable[Producto], consulta: str) -> list[Producto]:
    nombre = consulta.strip().casefold()
    return [producto for producto in productos if nombre in producto.nombre.casefold()]


def filtrar_productos(
    productos: Iterable[Producto], categoria: str | None, solo_ofertas: bool
) -> list[Producto]:
    return [
        producto
        for producto in productos
        if (categoria is None or producto.categoria == categoria)
        and (not solo_ofertas or producto.oferta)
    ]


def ordenar_productos(productos: Iterable[Producto], orden: str) -> list[Producto]:
    if orden in ("menor", "mayor"):
        return sorted(productos, key=lambda producto: producto.precio, reverse=orden == "mayor")
    return list(productos)


def consultar_catalogo(
    consulta: str = "",
    categoria: str | None = None,
    solo_ofertas: bool = False,
    orden: str = "original",
) -> list[Producto]:
    filtrados = filtrar_productos(obtener_productos(), categoria, solo_ofertas)
    coincidencias = buscar_productos(filtrados, consulta)
    return ordenar_productos(coincidencias, orden)


def crear_carrito() -> Carrito:
    return {}


def agregar_producto(carrito: Carrito, producto: Producto) -> None:
    carrito[producto] = carrito.get(producto, 0) + 1


def quitar_producto(carrito: Carrito, producto: Producto) -> None:
    carrito.pop(producto, None)


def resumir_carrito(carrito: Carrito) -> tuple[list[tuple[Producto, int, int]], int, int]:
    filas = [
        (producto, cantidad, producto.precio * cantidad)
        for producto, cantidad in carrito.items()
    ]
    unidades = sum(cantidad for _, cantidad, _ in filas)
    total = sum(subtotal for _, _, subtotal in filas)
    return filas, unidades, total
