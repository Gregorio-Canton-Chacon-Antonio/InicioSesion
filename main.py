import flet as ft

def main(page: ft.Page):
    page.title = "Inicio de Sesion"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.bgcolor = "#e0e0e0"

    snack = ft.SnackBar(content=ft.Text(""))
    page.overlay.append(snack)

    avatar = ft.CircleAvatar(
        radius=45,
        bgcolor="#9e9e9e",
        content=ft.Icon(ft.Icons.PERSON, size=50, color="white")
    )

    usuario = ft.TextField(
        label="Usuario",
        width=260,
        border_radius=8,
        border_color="#757575",
        focused_border_color="#424242"
    )
    contrasena = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        width=260,
        border_radius=8,
        border_color="#757575",
        focused_border_color="#424242"
    )

    def iniciar_sesion(e):
        error = False
        if usuario.value.strip() == "":
            usuario.error_text = "El usuario es obligatorio"
            error = True
        else:
            usuario.error_text = None

        if contrasena.value.strip() == "":
            contrasena.error_text = "La contraseña es obligatoria"
            error = True
        else:
            contrasena.error_text = None

        if error:
            snack.content = ft.Text("Debes completar los campos")
            snack.open = True
            page.update()
            return

        mostrar_app()

    def mostrar_app():
        page.clean()
        page.bgcolor = "#f5f5f5"
        page.vertical_alignment = ft.MainAxisAlignment.START

        vistas = [
            ft.Column([ft.Text("Bienvenido al Sistema", size=24, color="#212121"),
                       ft.Text("Has iniciado sesión correctamente", color="#424242")],
                      alignment=ft.MainAxisAlignment.CENTER,
                      horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                      expand=True),
            ft.Column([ft.Text("Explorar", size=24, color="#212121")],
                      alignment=ft.MainAxisAlignment.CENTER,
                      horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                      expand=True),
            ft.Column([ft.Text(f"HolaaA!", size=24, color="#212121")],
                      alignment=ft.MainAxisAlignment.CENTER,
                      horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                      expand=True),
        ]

        contenido = ft.Container(content=vistas[0], expand=True)

        def cambiar_tab(e):
            contenido.content = vistas[e.control.selected_index]
            page.update()

        nav_bar = ft.NavigationBar(
            destinations=[
                ft.NavigationBarDestination(icon=ft.Icons.HOME, label="Inicio"),
                ft.NavigationBarDestination(icon=ft.Icons.SEARCH, label="Explorar"),
                ft.NavigationBarDestination(icon=ft.Icons.PERSON, label="Perfil"),
            ],
            bgcolor="#424242",
            indicator_color="#9e9e9e",
            on_change=cambiar_tab
        )

        page.add(contenido, nav_bar)

    boton_login = ft.ElevatedButton(
        "Iniciar sesion",
        on_click=iniciar_sesion,
        style=ft.ButtonStyle(
            bgcolor="#616161",
            color="white",
            shape=ft.RoundedRectangleBorder(radius=8)
        )
    )

    formulario = ft.Container(
        content=ft.Column(
            [
                avatar,
                ft.Text("Iniciar Sesion", size=26, weight=ft.FontWeight.BOLD, color="#212121"),
                usuario,
                contrasena,
                boton_login,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        ),
        padding=30,
        bgcolor="#fafafa",
        border_radius=12,
        shadow=ft.BoxShadow(blur_radius=8, color="#9e9e9e")
    )

    page.add(formulario)

ft.app(target=main)
