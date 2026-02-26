 #trabajo Angel Daniel Cortes garcia , Tomas Alejandro Garcia Benavides
#lenguaje de programacion 2

class Pila:
    def __init__(self):
        self.items = []

    def esta_vacia(self):

        return len(self.items) == 0

    def apilar(self, item):
        self.items.append(item)

    def desapilar(self):
        if not self.esta_vacia():
            return self.items.pop()
        else:
            return None

    def ver_tope(self):
        if not self.esta_vacia():
            return self.items[-1]
        else:
            return None

    def tamano(self):
        return len(self.items)

    def mostrar(self):
        return self.items

def menu():
    pila = Pila()
    while True:
        print("\n" + "="*35)
        print("  MENÚ DE OPERACIONES CON PILAS")
        print("="*35)
        print("1. Apilar (Push)")
        print("2. Desapilar (Pop)")
        print("3. Ver elemento en la cima (Peek)")
        print("4. Comprobar si está vacía")
        print("5. Ver tamaño de la pila")
        print("6. Mostrar todos los elementos")
        print("7. Salir")
        print("-" * 35)

        opcion = input("Seleccione una opción (1-7): ")

        if opcion == '1':
            elemento = input("Ingrese el elemento a apilar: ")
            pila.apilar(elemento)
            print(f" '{elemento}' apilado correctamente.")
        
        elif opcion == '2':
            elemento = pila.desapilar()
            if elemento is not None:
                print(f" Elemento '{elemento}' desapilado.")
            else:
                print(" Error: La pila está vacía. No hay nada que desapilar.")
        
        elif opcion == '3':
            elemento = pila.ver_tope()
            if elemento is not None:
                print(f" El elemento en la cima es: '{elemento}'.")
            else:
                print(" La pila está vacía.")
        
        elif opcion == '4':
            if pila.esta_vacia():
                print(" La pila no tiene elementos.")
            else:
                print(" La pila aun tiene elementos.")
        
        elif opcion == '5':
            print(f" El tamaño actual de la pila es: {pila.tamano()} elemento(s).")
        
        elif opcion == '6':
            if pila.esta_vacia():
                print(" La pila está vacía.")
            else:
                print(f" Contenido de la pila (Base ---> Cima): {pila.mostrar()}")
        
        elif opcion == '7':
            print(" Salir del programa")
            break
        
        else:
            print(" Opción no válida. Por favor, seleccione un número del 1 al 7.")


if __name__ == "__main__":
    menu()