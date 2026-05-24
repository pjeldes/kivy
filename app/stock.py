import sqlite3
import datetime
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.camera import Camera

class DatabaseHandler:
    def __init__(self, db_name='inventario.db'):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        query = '''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT UNIQUE,
            cantidad INTEGER
        )
        '''
        self.conn.execute(query)
        self.conn.commit()

    def add_product(self, nombre, cantidad):
        cursor = self.conn.cursor()
        cursor.execute("SELECT cantidad FROM productos WHERE nombre=?", (nombre,))
        result = cursor.fetchone()
        if result:
            new_quantity = result[0] + cantidad
            cursor.execute("UPDATE productos SET cantidad=? WHERE nombre=?", (new_quantity, nombre))
        else:
            cursor.execute("INSERT INTO productos (nombre, cantidad) VALUES (?, ?)", (nombre, cantidad))
        self.conn.commit()

    def get_products(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, nombre, cantidad FROM productos")
        return cursor.fetchall()

class IngresoScreen(Screen):
    def submit_form(self):
        # Se obtiene el nombre del producto seleccionado desde el Spinner
        nombre = self.ids.product_spinner.text
        cantidad_text = self.ids.quantity_input.text
        cantidad = int(cantidad_text) if cantidad_text.isdigit() else 0

        # Se verifica que se haya seleccionado un producto válido y que se ingrese cantidad
        if nombre != "Seleccione Producto" and cantidad:
            app = App.get_running_app()
            app.db_handler.add_product(nombre, cantidad)
            self.ids.quantity_input.text = ""
            # Actualizar lista en la pantalla de stock
            vista_screen = app.root.get_screen('vista_stock')
            vista_screen.update_list()
            print(f"Ingreso registrado - Producto: {nombre}, Cantidad: {cantidad}")
        else:
            print("Por favor, seleccione un producto y especifique una cantidad válida.")

class VistaStockScreen(Screen):
    def on_pre_enter(self):
        self.update_list()

    def update_list(self):
        app = App.get_running_app()
        products = app.db_handler.get_products()
        self.ids.rv.data = [{"text": f"{nombre}: {cantidad}"} for (_id, nombre, cantidad) in products]

class CameraScreen(Screen):
    def capture_photo(self):
        now = datetime.datetime.now()
        filename = "photo_" + now.strftime("%Y%m%d_%H%M%S") + ".png"
        self.ids.camera.export_to_png(filename)
        print(f"Fotografía guardada como {filename}")

class StockScreenManager(ScreenManager):
    pass

class StockApp(App):
    def build(self):
        self.db_handler = DatabaseHandler()
        return StockScreenManager()

if __name__ == '__main__':
    StockApp().run()
