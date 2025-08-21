from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
import random

class FilmeApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=20, spacing=15)

        titulo = Label(text="Sugeridor de Filmes",
                       font_size=28,
                       size_hint=(1, 0.2),
                       bold=True)

        self.nome_input = TextInput(
            hint_text="Digite seu nome...",
            multiline=False,
            font_size=20,
            size_hint=(1, 0.2)
        )

        botao = Button(
            text="Sugerir Filme",
            font_size=22,
            background_color=(0.2, 0.6, 1, 1),
            color=(1, 1, 1, 1),
            size_hint=(1, 0.2)
        )
        botao.bind(on_press=self.sugerir_filme)

        self.resultado = Label(
            text="",
            font_size=22,
            size_hint=(1, 0.4)
        )

        layout.add_widget(titulo)
        layout.add_widget(self.nome_input)
        layout.add_widget(botao)
        layout.add_widget(self.resultado)

        return layout

    def sugerir_filme(self, instance):
        nome = self.nome_input.text.strip()
        filmes = ["Matrix", "Toy Story", "Avatar", "O Rei Leão", "Homem-Aranha"]

        if nome == "":
            self.resultado.text = "Por favor, digite seu nome."
        else:
            filme = random.choice(filmes)
            self.resultado.text = f"Olá, {nome}! Sua sugestão de filme é: {filme}"

if __name__ == "__main__":
    FilmeApp().run()
