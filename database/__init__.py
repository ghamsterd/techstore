from dataclasses import dataclass


@dataclass(frozen=True)
class Producto:
    id: str
    nombre: str
    precio: int
    imagen: str
    categoria: str
    oferta: bool = False


_PRODUCTOS = (
    Producto("laptop-nova-14", "Laptop Nova 14", 389900, "laptop-nova-14.png", "Computadoras"),
    Producto("auriculares-pulse", "Auriculares Pulse", 39900, "auriculares-pulse.png", "Audio", oferta=True),
    Producto("monitor-vision-27", "Monitor Vision 27", 124900, "monitor-vision-27.png", "Monitores"),
    Producto("teclado-core", "Teclado Core", 29900, "teclado-core.png", "Accesorios"),
    # Componentes para PC
    Producto("procesador-atlas-6", "Procesador Atlas 6", 84900, "procesador-atlas-6.png", "Componentes"),
    Producto("procesador-atlas-8", "Procesador Atlas 8", 144900, "procesador-atlas-8.png", "Componentes"),
    Producto("grafica-vector-8gb", "Tarjeta gráfica Vector 8 GB", 179900, "grafica-vector-8gb.png", "Componentes"),
    Producto("grafica-vector-16gb", "Tarjeta gráfica Vector 16 GB", 339900, "grafica-vector-16gb.png", "Componentes"),
    Producto("placa-forge-b650", "Placa madre Forge B650", 109900, "placa-forge-b650.png", "Componentes"),
    Producto("placa-forge-b760", "Placa madre Forge B760", 104900, "placa-forge-b760.png", "Componentes"),
    Producto("ram-flux-ddr5-32gb", "Memoria RAM Flux DDR5 32 GB", 64900, "ram-flux-ddr5-32gb.png", "Componentes"),
    Producto("ssd-volt-nvme-1tb", "SSD NVMe Volt 1 TB", 44900, "ssd-volt-nvme-1tb.png", "Componentes"),
    Producto("ssd-volt-sata-2tb", "SSD SATA Volt 2 TB", 74900, "ssd-volt-sata-2tb.png", "Componentes"),
    Producto("fuente-titan-750w", "Fuente de poder Titan 750 W", 56900, "fuente-titan-750w.png", "Componentes"),
    Producto("gabinete-prism-atx", "Gabinete Prism ATX", 52900, "gabinete-prism-atx.png", "Componentes"),
    Producto("refrigeracion-frost-240", "Refrigeración líquida Frost 240", 67900, "refrigeracion-frost-240.png", "Componentes"),
    # Consolas
    Producto("xbox-series-x", "Xbox Series X", 289900, "xbox-series-x.png", "Consolas"),
    Producto("xbox-series-s", "Xbox Series S", 179900, "xbox-series-s.png", "Consolas"),
    Producto("xbox-one-x", "Xbox One X", 144900, "xbox-one-x.png", "Consolas"),
    Producto("playstation-5-slim-digital", "PlayStation 5 Slim Digital", 254900, "playstation-5-slim-digital.png", "Consolas"),
    Producto("playstation-5-pro", "PlayStation 5 Pro", 379900, "playstation-5-pro.png", "Consolas"),
    Producto("playstation-4-slim", "PlayStation 4 Slim", 129900, "playstation-4-slim.png", "Consolas"),
    Producto("nintendo-switch-oled", "Nintendo Switch OLED", 179900, "nintendo-switch-oled.png", "Consolas"),
    Producto("nintendo-switch-lite", "Nintendo Switch Lite", 109900, "nintendo-switch-lite.png", "Consolas"),
    # Periféricos y accesorios
    Producto("monitor-horizon-32", "Monitor Horizon 32", 154900, "monitor-horizon-32.png", "Monitores"),
    Producto("monitor-studio-24", "Monitor Studio 24", 72900, "monitor-studio-24.png", "Monitores"),
    Producto("teclado-tactile-75", "Teclado mecánico Tactile 75", 32900, "teclado-tactile-75.png", "Accesorios"),
    Producto("teclado-air-mini", "Teclado inalámbrico Air Mini", 21900, "teclado-air-mini.png", "Accesorios"),
    Producto("raton-vortex", "Ratón gaming Vortex", 17900, "raton-vortex.png", "Accesorios"),
    Producto("raton-ergo-vertical", "Ratón ergonómico Ergo Vertical", 25900, "raton-ergo-vertical.png", "Accesorios"),
    Producto("audifonos-arena-usb", "Audífonos Arena USB", 27900, "audifonos-arena-usb.png", "Audio"),
    Producto("audifonos-wave-bluetooth", "Audífonos Wave Bluetooth", 24900, "audifonos-wave-bluetooth.png", "Audio"),
    Producto("control-nova-pro-pc", "Control Nova Pro PC", 28900, "control-nova-pro-pc.png", "Accesorios"),
    Producto("control-arcade-stick", "Control Arcade Stick", 49900, "control-arcade-stick.png", "Accesorios"),
)


def obtener_productos() -> tuple[Producto, ...]:
    return _PRODUCTOS
