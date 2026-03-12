import flet as ft

def main(page: ft.Page):
    page.title = "Inicio de Sesión"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    usuario = ft.TextField(label="Usuario", width=250)
    contrasena = ft.TextField(label="Contraseña", password=True, can_reveal_password=True, width=250)
    boton_login = ft.ElevatedButton(content=ft.Text("Iniciar sesion"))

    page.add(
        ft.Column(
            [
                ft.Text("Iniciar Sesion", size=24, weight=ft.FontWeight.BOLD),
                usuario,
                contrasena,
                boton_login,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

ft.app(target=main)
