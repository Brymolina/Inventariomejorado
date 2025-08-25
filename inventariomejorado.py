# Sistema de Inventarios Mejorado - Chocobananos
# Este programa genera un inventario de chocobananos,
# con almacenamiento persistente en archivos y manejo de excepciones.

import os

class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"ID: {self.id} | Nombre: {self.nombre} | Cantidad: {self.cantidad} | Precio: ${self.precio:.2f}"

    def to_line(self):
        """Convierte el producto a una línea de texto para guardarlo en el archivo."""
        return f"{self.id},{self.nombre},{self.cantidad},{self.precio}\n"

    @staticmethod
    def from_line(linea):
        """Crea un objeto Producto desde una línea de texto."""
        try:
            id_producto, nombre, cantidad, precio = linea.strip().split(",")
            return Producto(id_producto, nombre, int(cantidad), float(precio))
        except ValueError:
            print(" Error: Línea corrupta en archivo de inventario ->", linea.strip())
            return None


class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.productos = []
        self.archivo = archivo
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        """Carga los productos desde el archivo de inventario."""
        if not os.path.exists(self.archivo):
            print(" No existe archivo de inventario. Se creará uno nuevo.")
            self.guardar_en_archivo()  # crea archivo vacío
            return
        try:
            with open(self.archivo, "r", encoding="utf-8") as f:
                for linea in f:
                    producto = Producto.from_line(linea)
                    if producto:
                        self.productos.append(producto)
            print(" Inventario cargado desde archivo.")
        except FileNotFoundError:
            print(" Error: No se encontró el archivo de inventario.")
        except PermissionError:
            print(" Error: No tienes permisos para leer el archivo.")
        except Exception as e:
            print(f" Error inesperado al leer el archivo: {e}")

    def guardar_en_archivo(self):
        """Guarda todos los productos en el archivo de inventario."""
        try:
            with open(self.archivo, "w", encoding="utf-8") as f:
                for p in self.productos:
                    f.write(p.to_line())
        except PermissionError:
            print(" Error: No tienes permisos para escribir en el archivo.")
        except Exception as e:
            print(f" Error inesperado al guardar en el archivo: {e}")

    def agregar_producto(self, producto):
        for p in self.productos:
            if p.id == producto.id:
                print(" Error: Ya existe un producto con ese ID.")
                return
        self.productos.append(producto)
        self.guardar_en_archivo()
        print(" Producto agregado y guardado en archivo.")

    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.id == id_producto:
                self.productos.remove(p)
                self.guardar_en_archivo()
                print(" Producto eliminado y archivo actualizado.")
                return
        print(" No se encontró el producto con ese ID.")

    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        for p in self.productos:
            if p.id == id_producto:
                if cantidad is not None:
                    p.cantidad = cantidad
                if precio is not None:
                    p.precio = precio
                self.guardar_en_archivo()
                print(" Producto actualizado y archivo guardado.")
                return
        print(" No se encontró el producto con ese ID.")

    def buscar_producto(self, nombre):
        encontrados = [p for p in self.productos if nombre.lower() in p.nombre.lower()]
        if encontrados:
            for p in encontrados:
                print(p)
        else:
            print(" No se encontraron productos con ese nombre.")

    def mostrar_todos(self):
        if not self.productos:
            print(" Inventario vacío.")
        else:
            print(" Inventario actual:")
            for p in self.productos:
                print(p)


def menu():
    inventario = Inventario()

    while True:
        print(" SISTEMA DE INVENTARIO - CHOCOBANANOS")
        print("1. Añadir Chocobananos")
        print("2. Eliminar Chocobananos")
        print("3. Actualizar Chocobananos")
        print("4. Buscar Chocobananos por nombre")
        print("5. Mostrar todo el inventario")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                id_producto = input("Ingrese ID: ")
                nombre = input("Ingrese nombre del producto: ")
                cantidad = int(input("Ingrese cantidad: "))
                precio = float(input("Ingrese precio: "))
                producto = Producto(id_producto, nombre, cantidad, precio)
                inventario.agregar_producto(producto)
            except ValueError:
                print(" Error: Ingresó un valor inválido para cantidad o precio.")

        elif opcion == "2":
            id_producto = input("Ingrese ID del producto a eliminar: ")
            inventario.eliminar_producto(id_producto)

        elif opcion == "3":
            id_producto = input("Ingrese ID del producto a actualizar: ")
            cantidad = input("Nueva cantidad (deje vacío si no cambia): ")
            precio = input("Nuevo precio (deje vacío si no cambia): ")

            try:
                cantidad = int(cantidad) if cantidad else None
                precio = float(precio) if precio else None
                inventario.actualizar_producto(id_producto, cantidad, precio)
            except ValueError:
                print("Error: Ingresó un valor inválido para cantidad o precio.")

        elif opcion == "4":
            nombre = input("Ingrese el nombre a buscar: ")
            inventario.buscar_producto(nombre)

        elif opcion == "5":
            inventario.mostrar_todos()

        elif opcion == "6":
            print(" Gracias por usar el sistema de inventario de Chocobananos.")
            input("Presiona Enter para cerrar el programa...")
            break

        else:
            print(" Opción inválida, intente de nuevo.")


if __name__ == "__main__":
    menu()