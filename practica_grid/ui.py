from kivy.uix import gridlayout, boxlayout, label, button, widget, textinput
from kivy.app import App

class CalcZone(boxlayout.BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        

class Calculadora(gridlayout.GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        ## Aqui empueza nuestro codigo
        # Orden 4x4
        self.cols = 4
        self.rows = 4

        ## Botones

        sum_button = button.Button(text = "+")
        less_button =button.Button(text = "-")
        mul_button = button.Button(text = "X")
        div_button = button.Button(text = "/")
        equal_button = button.Button(text = "=")

        ## zona de calculo
        calc = textinput.TextInput(text = "hello")

        #Buttons = [sum_button, less_button, mul_button, div_button, equal_button]


        for index in range(16):
            if index == 0:
                self.add_widget(calc)
            elif index == 4:
                self.add_widget(sum_button)
            elif index == 5:
                self.add_widget(less_button)
            elif index == 6:
                self.add_widget(mul_button)
            elif index == 7:
                self.add_widget(div_button)
            elif index == 15:
                self.add_widget(equal_button)

            else:
                self.add_widget(widget.Widget())



class MyApp(App):
    def build(self):
        return Calculadora()


if __name__ == "__main__":
    MyApp().run()