import flet as ft


def app(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT

    hello_history = []
    history_file = "history.txt"

    def change_theme(_):
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
        page.update()

    def say_hello(_):
        text = input_field.value if input_field.value else ""

        if text.strip():

            hello_history.append(text)

            if len(hello_history) > 5:
                hello_history.pop(0)

            f = open(history_file, "w", encoding="utf-8")
            for item in hello_history:
                f.write(item + "\n")
            f.close()

            plain_text.value = "История приветствий:\n" + "\n".join(hello_history)

            input_field.value = ""
            input_field.border_color = None

        else:
            input_field.label = "Не отправляйте пустую строку!"
            input_field.border_color = ft.Colors.RED_900

        page.update()

    input_field = ft.TextField(
        label="Введите что-нибудь",
        on_submit=say_hello,
        hint_text="John Doe",
    )

    plain_text = ft.Text()

    icon_btn = ft.IconButton(
        icon=ft.Icons.SEND,
        on_click=say_hello
    )

    theme_btn = ft.IconButton(
        icon=ft.Icons.CHANGE_CIRCLE,
        on_click=change_theme
    )

    buttons = ft.Row([input_field, icon_btn])

    page.add(buttons, plain_text, theme_btn)


ft.run(app, view=ft.AppView.WEB_BROWSER)



#Я добавила два новых пункта: история теперь сохраняется в файл history.txt, 
# чтобы не пропадала после закрытия программы, 
# и хранится только последние пять приветствий — 
# старые автоматически удаляются. 
# Для этого я использовала списки, условия и работу с файлами. 
# Интерфейс состоит из поля ввода, кнопок и текста для истории.