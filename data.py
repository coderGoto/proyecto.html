import flet as ft
from flet import Colors

def main(page: ft.Page):
    page.title = "Tienda de Vehículos"
    page.theme_mode = "LIGHT"
    page.scroll = "AUTO"
    page.window_width = 1200
    page.window_height = 800

    carrito = []
    resumen_carrito = ft.Text("Carrito vacío", size=16, color=Colors.BLUE_GREY_800)
    filtro_texto = ft.TextField(label="Buscar vehículo...", on_change=lambda e: actualizar_tabs(), border_radius=10, filled=True)

    nombre_input = ft.TextField(label="Nombre completo", border_radius=10, filled=True)
    dpi_input = ft.TextField(label="DPI o ID", border_radius=10, filled=True)
    telefono_input = ft.TextField(label="Teléfono", border_radius=10, filled=True)
    correo_input = ft.TextField(label="Correo electrónico", border_radius=10, filled=True)
    dias_input = ft.TextField(
        label="Días de renta",
        keyboard_type=ft.KeyboardType.NUMBER,
        value="1",
        border_radius=10,
        filled=True
    )

    productos = {
        "Motos": {
            "Yamaha": [
                {"nombre": "Yamaha YZF-R3", "precio_por_dia": 150.00, "imagen": "https://cdn1.polaris.com/globalassets/yamaha/2023/motorcycle/supersport/yzf-r3/gallery/2023-yamaha-yzf-r3-eu-team-yamaha-blue-static-001-03.jpg"},
                {"nombre": "Yamaha MT-07", "precio_por_dia": 220.00, "imagen": "https://cdn.dealerspike.com/imglib/v1/800x600/imglib/trimsdb/13733241-0-2022-Yamaha-MT-07.jpg"},
                {"nombre": "Yamaha FZ25", "precio_por_dia": 180.00, "imagen": "https://www.totalmotorcycle.com/wp-content/uploads/2021/08/2022-Yamaha-FZ25b.jpg"},
            ],
            "Honda": [
                {"nombre": "Honda CBR500R", "precio_por_dia": 200.00, "imagen": "https://powersports.honda.com/-/media/products/motorcycle/2022/cbr500r/overview/2022-cbr500r-grand-prix-red-right-front-3qtr.jpg"},
                {"nombre": "Honda CB650R", "precio_por_dia": 250.00, "imagen": "https://www.motorcyclespecs.co.za/Gallery/Honda%20CB650R%202019.jpg"},
                {"nombre": "Honda Navi", "precio_por_dia": 120.00, "imagen": "https://powersports.honda.com/-/media/products/motorcycle/2022/navi/overview/2022-honda-navi-red-right-front-3qtr.jpg"},
            ],
            "Suzuki": [
                {"nombre": "Suzuki GSX-R750", "precio_por_dia": 260.00, "imagen": "https://mcn-images.bauersecure.com/wp-images/12420/suzuki-gsx-r750.jpg"},
                {"nombre": "Suzuki V-Strom 650", "precio_por_dia": 240.00, "imagen": "https://www.totalmotorcycle.com/wp-content/uploads/2021/03/2022-Suzuki-V-Strom650XTb.jpg"},
                {"nombre": "Suzuki Burgman Street", "precio_por_dia": 130.00, "imagen": "https://static.autox.com/uploads/bikes/2023/05/suzuki-burgman-street-125.jpg"},
            ],
            "KTM": [
                {"nombre": "KTM Duke 390", "precio_por_dia": 210.00, "imagen": "https://imgd.aeplcdn.com/642x361/n/cw/ec/138167/duke-390-right-front-three-quarter-2.jpeg"},
                {"nombre": "KTM RC 200", "precio_por_dia": 190.00, "imagen": "https://www.drivespark.com/images/2021-10/2022-ktm-rc-200-1633427886.jpg"},
                {"nombre": "KTM 250 Adventure", "precio_por_dia": 230.00, "imagen": "https://www.autocarindia.com/-/media/models/KTM-250-Adventure.jpg"},
            ],
            "Ducati": [
                {"nombre": "Ducati Panigale V2", "precio_por_dia": 600.00, "imagen": "https://www.ducati.com/ww/en/bikes/panigale/panigale-v2/._jcr_content/root/responsivegrid/slider_copy_copy/item_1613706077_cop/image.coreimg.jpeg/1646754172997/panigale-v2-ducati-red-my22-01-gallery-1920x1080.jpg"},
                {"nombre": "Ducati Scrambler Icon", "precio_por_dia": 450.00, "imagen": "https://www.ducati.com/ww/en/bikes/scrambler/icon/._jcr_content/root/responsivegrid/slider/item_1613740956/image.coreimg.jpeg/1646660200503/scrambler-icon-gallery-1920x1080.jpg"},
                {"nombre": "Ducati Multistrada V4", "precio_por_dia": 700.00, "imagen": "https://cdn.visordown.com/styles/amp_1200/s3/field/image/2021-ducati-multistrada-v4-s-02.jpg"},
            ],
            "Kawasaki": [
                {"nombre": "Kawasaki Ninja 400", "precio_por_dia": 240.00, "imagen": "https://www.totalmotorcycle.com/wp-content/uploads/2021/08/2022-Kawasaki-Ninja400a.jpg"},
                {"nombre": "Kawasaki Z650", "precio_por_dia": 260.00, "imagen": "https://www.kawasaki.es/es/products/images/22Z650_40R_4.jpg"}
            ]
        },
        "Carros": {
            "Toyota": [
                {"nombre": "Toyota Corolla", "precio_por_dia": 350.00, "imagen": "https://acnews.blob.core.windows.net/imgnews/large/NAZ_297b5bd0b4a5465c858b08b7ffcd0e93.jpg"},
                {"nombre": "Toyota Hilux", "precio_por_dia": 450.00, "imagen": "https://imgd.aeplcdn.com/1056x594/n/cw/ec/167123/hilux-exterior-right-front-three-quarter.jpeg"},
            ],
            "Hyundai": [
                {"nombre": "Hyundai Elantra", "precio_por_dia": 370.00, "imagen": "https://www.autonocion.com/wp-content/uploads/2023/01/Hyundai-Elantra-2023-USA.jpg"},
                {"nombre": "Hyundai Tucson", "precio_por_dia": 500.00, "imagen": "https://images.hgmsites.net/hug/2022-hyundai-tucson_100776447_h.jpg"},
            ],
            "Chevrolet": [
                {"nombre": "Chevrolet Spark", "precio_por_dia": 280.00, "imagen": "https://img.remediosdigitales.com/647f42/chevrolet-spark-2022-mexico-precio-versiones-informacion-ficha-tecnica-1/1366_2000.jpeg"},
                {"nombre": "Chevrolet Silverado", "precio_por_dia": 520.00, "imagen": "https://cdn.motor1.com/images/mgl/B0J7A/s3/2022-chevrolet-silverado-1500.webp"},
            ],
            "Ford": [
                {"nombre": "Ford F-150", "precio_por_dia": 550.00, "imagen": "https://hips.hearstapps.com/hmg-prod/images/2024-ford-f-150-raptor-101-64f8ac2ba0f29.jpg"},
                {"nombre": "Ford Mustang", "precio_por_dia": 600.00, "imagen": "https://cdn.motor1.com/images/mgl/BEJJx/s3/2024-ford-mustang.jpg"},
            ],
        }
    }

    tabs_control = ft.Tabs(expand=1, animation_duration=300)

    def agregar_al_carrito(nombre, precio):
        carrito.append((nombre, precio))
        total = sum(p for _, p in carrito)
        resumen = "\n".join([f"• {n} - Q{p:.2f}" for n, p in carrito])
        resumen_carrito.value = f"{resumen}\n\nTotal: Q{total:.2f}"
        page.update()

    def vaciar_carrito(e):
        carrito.clear()
        resumen_carrito.value = "Carrito vacío"
        page.update()

    def confirmar_reserva(e):
        if not all([nombre_input.value, dpi_input.value, telefono_input.value, correo_input.value]):
            page.snack_bar = ft.SnackBar(ft.Text("Por favor, complete todos los campos de información.", color=Colors.WHITE), bgcolor=Colors.RED_600)
            page.snack_bar.open = True
            page.update()
            return
        
        try:
            dias = int(dias_input.value)
            if dias <= 0:
                raise ValueError
        except (ValueError, TypeError):
            page.snack_bar = ft.SnackBar(ft.Text("Días de renta debe ser un número entero mayor que 0.", color=Colors.WHITE), bgcolor=Colors.RED_600)
            page.snack_bar.open = True
            page.update()
            return

        if not carrito:
            page.snack_bar = ft.SnackBar(ft.Text("El carrito está vacío.", color=Colors.WHITE), bgcolor=Colors.RED_600)
            page.snack_bar.open = True
            page.update()
            return

        total = sum(p for _, p in carrito) * dias

        detalles = f"""
🧾 Detalles de la Reserva
- Nombre: {nombre_input.value}
- DPI: {dpi_input.value}
- Teléfono: {telefono_input.value}
- Correo: {correo_input.value}
- Días de renta: {dias}
- Subtotal: Q{sum(p for _, p in carrito):.2f}
- Total: Q{total:.2f}
"""
        page.dialog = ft.AlertDialog(
            title=ft.Text("✅ Reserva Exitosa", weight="bold"), 
            content=ft.Text(detalles, size=14),
            actions=[
                ft.TextButton("Cerrar", on_click=lambda e: page.close_dialog())
            ]
        )
        page.dialog.open = True
        page.update()

    def crear_tarjeta_vehiculo(v):
        return ft.Card(
            elevation=5,
            content=ft.Container(
                content=ft.Column([
                    ft.Image(src=v["imagen"], width=300, height=180, fit=ft.ImageFit.COVER, border_radius=10),
                    ft.Text(v["nombre"], size=16, weight="bold"),
                    ft.Text(f"Precio por día: Q{v['precio_por_dia']:.2f}", color=Colors.BLUE_GREY_600),
                    ft.ElevatedButton(
                        "Agregar al carrito",
                        icon=ft.icons.SHOPPING_CART,
                        on_click=lambda e, item=v: agregar_al_carrito(item["nombre"], item["precio_por_dia"]),
                        bgcolor=Colors.BLUE_GREY_900,
                        color=Colors.WHITE
                    )
                ]),
                padding=10,
                border_radius=10,
                bgcolor=Colors.WHITE
            )
        )

    def actualizar_tabs():
        texto_filtro = filtro_texto.value.lower()
        tabs = []

        for tipo, marcas in productos.items():
            marcas_tabs = []
            for marca, vehiculos in marcas.items():
                tarjetas = [crear_tarjeta_vehiculo(v) for v in vehiculos if texto_filtro in v["nombre"].lower()]
                if tarjetas:
                    marcas_tabs.append(ft.Tab(text=marca, content=ft.Wrap(tarjetas, spacing=15, run_spacing=15)))

            if marcas_tabs:
                tabs.append(ft.Tab(text=tipo, content=ft.Tabs(tabs=marcas_tabs, expand=1)))

        tabs_control.tabs = tabs
        page.update()

    actualizar_tabs()

    carrito_view = ft.Container(
        content=ft.Column([
            ft.Text("🛒 Carrito de Compras", size=20, weight="bold"),
            resumen_carrito,
            ft.ElevatedButton(
                "Vaciar Carrito",
                on_click=vaciar_carrito,
                bgcolor=Colors.RED_800,
                color=Colors.WHITE,
                icon=ft.icons.DELETE_FOREVER
            ),
            ft.Divider(),
            ft.Text("📋 Formulario de Reserva", size=18, weight="bold"),
            nombre_input,
            dpi_input,
            telefono_input,
            correo_input,
            dias_input,
            ft.ElevatedButton("✅ Confirmar reserva", on_click=confirmar_reserva, bgcolor=Colors.GREEN_800, color=Colors.WHITE)
        ], scroll="AUTO"),
        padding=20,
        border_radius=10,
        bgcolor=Colors.BLUE_GREY_50,
        expand=1,
    )

    page.add(
        ft.Column([
            filtro_texto,
            ft.ResponsiveRow([
                ft.Column([tabs_control], col={"sm": 12, "lg": 9}),
                ft.Column([carrito_view], col={"sm": 12, "lg": 3})
            ], spacing=20)
        ])
    )

ft.app(target=main, view=ft.AppView.WEB_BROWSER)