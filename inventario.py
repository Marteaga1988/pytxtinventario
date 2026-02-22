# ==============================
# CLASE PRODUCTO
# ==============================

class Producto:
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad


# ==============================
# CLASE INVENTARIO
# ==============================

class Inventario:
    def __init__(self):
        self.productos = []
        self.cargar_desde_archivo()

    # ------------------------------
    # CARGAR PRODUCTOS DESDE ARCHIVO
    # ------------------------------
    def cargar_desde_archivo(self):
        try:
            with open("inventario.txt", "r") as archivo:
                for linea in archivo:
                    nombre, precio, cantidad = linea.strip().split(",")
                    self.productos.append(
                        Producto(nombre, float(precio), int(cantidad))
                    )
            print("Inventario cargado correctamente.")
        except FileNotFoundError:
            print("Archivo no encontrado. Se creará uno nuevo.")
            open("inventario.txt", "w").close()
        except Exception as e:
            print(f"Error al cargar el archivo: {e}")

    # ------------------------------
    # GUARDAR PRODUCTOS EN ARCHIVO
    # ------------------------------
    def guardar_en_archivo(self):
        try:
            with open("inventario.txt", "w") as archivo:
                for producto in self.productos:
                    archivo.write(f"{producto.nombre},{producto.precio},{producto.cantidad}\n")
            print("Cambios guardados en el archivo correctamente.")
        except PermissionError:
            print("Error: No tienes permisos para escribir en el archivo.")
        except Exception as e:
            print(f"Ocurrió un error inesperado: {e}")

    # ------------------------------
    # AGREGAR PRODUCTO
    # ------------------------------
    def agregar_producto(self):
        try:
            nombre = input("Nombre del producto: ")
            precio = float(input("Precio: "))
            cantidad = int(input("Cantidad: "))

            nuevo = Producto(nombre, precio, cantidad)
            self.productos.append(nuevo)
            self.guardar_en_archivo()
            print("Producto agregado exitosamente.")

        except ValueError:
            print("Error: Precio y cantidad deben ser números válidos.")

    # ------------------------------
    # MOSTRAR PRODUCTOS
    # ------------------------------
    def mostrar_productos(self):
        if not self.productos:
            print("No hay productos en el inventario.")
            return

        for producto in self.productos:
            print(f"Nombre: {producto.nombre} | Precio: {producto.precio} | Cantidad: {producto.cantidad}")

    # ------------------------------
    # ELIMINAR PRODUCTO
    # ------------------------------
    def eliminar_producto(self):
        nombre = input("Ingrese el nombre del producto a eliminar: ")
        for producto in self.productos:
            if producto.nombre == nombre:
                self.productos.remove(producto)
                self.guardar_en_archivo()
                print("Producto eliminado correctamente.")
                return
        print("Producto no encontrado.")


# ==============================
# MENÚ PRINCIPAL
# ==============================

def menu():
    inventario = Inventario()

    while True:
        print("\n--- SISTEMA DE INVENTARIO ---")
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Eliminar producto")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            inventario.agregar_producto()
        elif opcion == "2":
            inventario.mostrar_productos()
        elif opcion == "3":
            inventario.eliminar_producto()
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()