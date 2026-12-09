from dataclasses import dataclass


@dataclass(frozen=True)
class Producto:
    nombre: str
    precio: int
    imagen: str
    categoria: str
    oferta: bool = False


_PRODUCTOS = (
    Producto("Laptop Nova 14", 389900, "laptop-nova-14.png", "Computadoras"),
    Producto("Auriculares Pulse", 39900, "auriculares-pulse.png", "Audio", oferta=True),
    Producto("Monitor Vision 27", 124900, "monitor-vision-27.png", "Monitores"),
    Producto("Teclado Core", 29900, "teclado-core.png", "Accesorios"),
)


def obtener_productos() -> tuple[Producto, ...]:
    return _PRODUCTOS
