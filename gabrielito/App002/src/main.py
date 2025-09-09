import flet as ft
import time

def main(page: ft.Page):
    page.title="¿me perdonas?"
    page.bgcolor=ft.Colors.LIGHT_GREEN_800
    Page.horizontal_aligment=ft.CrossAxisAlignment.CENTER
    page.vertical_alignment=ft.MainAxisAlignment

    label=ft.text(
        "¿me perdonas?",
        style=ft.Textstile(sizz=40,weight = "bold")
        image = ft.Image(src="triste.png".width=200, height=200)
    button_yes=ft.ElevatedButton(text="si",color=ft.colors.GREEN,width=100,height=50)
    butonn_no=ft.ElevatedButton(text="no",color=ft.colors.RED,width=100,height=50)
    butonn_maybe=ft.ElevatedButton(text="Quizas",color=ft.colors.YELLOW,width=100,height=50)
def no_click(e):
    button_yes.width+=20
    button_yes.height+=10
    page.update()
def yes_click(e):
    image.src = "feliz.png"
    image.update()
def maybe_click(e):
    image.src="Quiza.png"
    image.update(print()
    
    time