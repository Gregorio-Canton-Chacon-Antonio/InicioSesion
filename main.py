import flet as ft

def main(page: ft.Page):
    page.title = "Inicio de Sesión 2000s"
    page.bgcolor = "#C0C0C0"  
    page.window_width = 400
    page.window_height = 300

    titulo = ft.Text(
        "Bienvenido",
        size=24,
        weight="bold",
        color="blue",
        bgcolor="yellow",
        text_align="center"
    )

    usuario = ft.TextField(
        label="Usuario",
        bgcolor="white",
        border_color="blue",
        width=300
    )

    contraseña = ft.TextField(
        label="Contraseña",
        password=True,
        bgcolor="white",
        border_color="blue",
        width=300
    )

    boton = ft.ElevatedButton(
        "Iniciar Sesión",
        bgcolor="navy",
        color="white"
    )

    page.add(
        ft.Column(
            [
                titulo,
                usuario,
                contraseña,
                boton
            ],
            alignment="center",
            horizontal_alignment="center",
            spacing=20
        )
    )

ft.app(target=main)