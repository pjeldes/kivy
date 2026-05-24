from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class Api(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.spacing = 10
        self.padding = 10

        #La funcion add_widget es propia de la clase layout

        self.add_widget(Label(text = "Nombre: "))
        self.add_widget(Button(text = "Enviar: "))
        self.add_widget(Label(text = "Email: ")) 


class MyApp(App):
    def build(self):
        return Api()

if __name__ == "__main__":
    MyApp().run()
