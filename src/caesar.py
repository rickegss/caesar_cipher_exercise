import flet as ft

def main(page: ft.Page):

    page.title = "Caesar Cipher Cryptography"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT
    page.light_theme = ft.Theme(
        color_scheme_seed="red"
    )

    input_text = ft.TextField(
        label="Insert text to cryptograph:",
        width=800,              
        multiline=True,    
        border_radius=8,   
        text_style=ft.TextStyle(size=16)
    )

    output_text = ft.TextField(
        label="Final Result",
        width=800,            
        multiline=True,   
        border_radius=8,   
        text_style=ft.TextStyle(size=16)
    )

    def caesar_cipher(e): 
        letter_number = {
            "a": 1,
            "b": 2,
            "c": 3,
            "d": 4,
            "e": 5,
            "f": 6,
            "g": 7,
            "h": 8,
            "i": 9,
            "j": 10,
            "k": 11,    
            "l": 12,
            "m": 13,
            "n": 14,
            "o": 15,
            "p": 16,
            "q": 17,
            "r": 18,
            "s": 19,
            "t": 20,
            "u": 21,
            "v": 22,
            "w": 23,
            "x": 24,
            "y": 25,
            "z": 26
      }

        text = input_text.value.lower()

        cryptograph = ''

        for letter in text:
            if letter in letter_number:
                initial_letter = letter_number.get(letter)
                cipher_number = initial_letter + 3
                if cipher_number <= 26:
                        cipher_letter = [k for k,v in letter_number.items() if v == cipher_number][0]
                else:
                    cipher_number -= 26 
                    cipher_letter = [k for k,v in letter_number.items() if v == cipher_number][0] 
                cryptograph += cipher_letter
            
            else:
                cryptograph += ' '
        
        output_text.value = cryptograph
        page.update()


    cryptograph_button = ft.ElevatedButton(
            content=ft.Text("Generate Caesar Cipher", size=18), 
            on_click=caesar_cipher,
            style=ft.ButtonStyle(
                padding=ft.padding.all(18)
            )
        )


    page.add(
        ft.Column(
            [
                ft.Text(
                    page.title, 
                    size=35,
                    weight=ft.FontWeight.BOLD
                ),
                input_text, 
                cryptograph_button, 
                output_text
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

ft.app(target=main)