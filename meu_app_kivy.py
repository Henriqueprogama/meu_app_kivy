from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

class MeuApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)
        self.label = Label(text='Olá, mundo do Python!', font_size=24)
        botao = Button(text='Clique aqui', on_press=self.mudar_texto)
        layout.add_widget(self.label)
        layout.add_widget(botao)
        return layout

    def mudar_texto(self, instance):
        self.label.text = 'Você clicou no botão! 🎉'

MeuApp().run()