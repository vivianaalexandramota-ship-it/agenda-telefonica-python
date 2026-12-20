# Biblioteca para el manejo de arreglos
import numpy as np
from dataclasses import dataclass

# Registro de los ocho datos del contacto
@dataclass
class RegistroContacto:
    nombre: str
    telefono: str
    correo: str
    categoria: str
    edad: int
    favorito: bool
    relacion: str
    cotizacion: float

# Clase encargada de almacenar y validar los datos del contacto
class Contacto:
    def __init__(self, nombre: str, telefono: str, correo: str,
                 categoria: str, edad: int, favorito: bool,
                 relacion: str, cotizacion: float):
        self.set_nombre(nombre)
        self.set_telefono(telefono)
        self.set_correo(correo)
        self.set_categoria(categoria)
        self.set_edad(edad)
        self.set_favorito(favorito)
        self.set_relacion(relacion)
        self.set_cotizacion(cotizacion)

    # Getters
    def get_nombre(self) -> str:
        return self.__nombre

    def get_telefono(self) -> str:
        return self.__telefono

    def get_correo(self) -> str:
        return self.__correo

    def get_categoria(self) -> str:
        return self.__categoria

    def get_edad(self) -> int:
        return self.__edad

    def get_favorito(self) -> bool:
        return self.__favorito

    def get_relacion(self) -> str:
        return self.__relacion

    def get_cotizacion(self) -> float:
        return self.__cotizacion

    # Setters con validaciones
    def set_nombre(self, nombre: str) -> None:
        if nombre.strip() != "":
            self.__nombre = nombre.strip()
        else:
            raise ValueError("El nombre no debe estar vacío")

    def set_telefono(self, telefono: str) -> None:
        telefono = telefono.strip()
        if telefono.isascii() and telefono.isdigit() and len(telefono) == 10:
            self.__telefono = telefono
        else:
            raise ValueError("El teléfono debe contener 10 dígitos")

    def set_correo(self, correo: str) -> None:
        correo = correo.strip()
        partes = correo.split("@")
        if (len(partes) == 2 and partes[0] != "" and
                "." in partes[1] and not partes[1].startswith(".") and
                not partes[1].endswith(".") and not any(c.isspace() for c in correo)):
            self.__correo = correo
        else:
            raise ValueError("El correo electrónico es incorrecto")

    def set_categoria(self, categoria: str) -> None:
        categoria = categoria.strip().lower()
        if categoria in ("familia", "trabajo", "otro"):
            self.__categoria = categoria
        else:
            raise ValueError("La categoría debe ser familia, trabajo u otro")

    def set_edad(self, edad: int) -> None:
        if type(edad) is int and edad >= 0 and edad <= 120:
            self.__edad = edad
        else:
            raise ValueError("La edad debe ser un entero entre 0 y 120 años")

    def set_favorito(self, favorito: bool) -> None:
        if isinstance(favorito, bool):
            self.__favorito = favorito
        else:
            raise ValueError("El favorito debe ser True o False")

    def set_relacion(self, relacion: str) -> None:
        relacion = relacion.strip().upper()
        if relacion in ("C", "P", "O"):
            self.__relacion = relacion
        else:
            raise ValueError("Debe escoger entre C, P u O")

    def set_cotizacion(self, cotizacion: float) -> None:
        if np.isfinite(cotizacion) and cotizacion >= 0:
            self.__cotizacion = cotizacion
        else:
            raise ValueError("La cotización debe ser un valor finito mayor o igual a cero")

    # Registro de los datos del contacto
    def obtener_registro(self) -> RegistroContacto:
        return RegistroContacto(self.__nombre, self.__telefono,
                                self.__correo, self.__categoria,
                                self.__edad, self.__favorito,
                                self.__relacion, self.__cotizacion)

# Clase encargada de gestionar los contactos
class Agenda:
    def __init__(self):
        self.__contactos = np.empty(100, dtype=object)
        self.__cantidad = 0

# Registra un contacto y controla la capacidad del vector    
    def registrar_contacto(self, contacto: Contacto) -> None:
        if self.__cantidad < 100:
            self.__contactos[self.__cantidad] = contacto
            self.__cantidad += 1
        else:
            raise ValueError("La agenda está llena")

    # Muestra los datos utilizando el registro
    def mostrar_contacto(self, contacto: Contacto) -> None:
        registro = contacto.obtener_registro()
        print(f"Nombre: {registro.nombre}")
        print(f"Teléfono: {registro.telefono}")
        print(f"Correo: {registro.correo}")
        print(f"Categoría: {registro.categoria}")
        print(f"Edad: {registro.edad}")
        print(f"Favorito: {'Sí' if registro.favorito else 'No'}")
        print(f"Relación: {registro.relacion} (C: cliente, P: proveedor, O: otro)")
        print(f"Cotización estimada: ${registro.cotizacion:.2f}")
        print("-" * 45)

 # Muestra los contactos almacenados
    def visualizar_contactos(self) -> None:
        if self.__cantidad == 0:
            print("No existen contactos registrados")
        else:
            for i in range(self.__cantidad):
                contacto = self.__contactos[i]
                self.mostrar_contacto(contacto)

# Realiza una búsqueda secuencial por nombre
    def consultar_contacto(self, nombre: str) -> None:
        nombre = nombre.strip().lower()
        encontrado = False
        for i in range(self.__cantidad):
            contacto = self.__contactos[i]
            if contacto.get_nombre().lower() == nombre:
                encontrado = True
                self.mostrar_contacto(contacto)

        if not encontrado:
            print("Contacto no encontrado")

# Genera el reporte mediante una matriz de 3 x 2
    def reporte_resumen(self) -> None:
        # Filas: familia, trabajo y otro
        # Columnas: favoritos y no favoritos
        matriz = np.zeros((3, 2), dtype=int)

        for i in range(self.__cantidad):
            contacto = self.__contactos[i]

            if contacto.get_categoria() == "familia":
                fila = 0
            elif contacto.get_categoria() == "trabajo":
                fila = 1
            else:
                fila = 2

            if contacto.get_favorito():
                columna = 0
            else:
                columna = 1

            matriz[fila, columna] += 1

        print("\n========== REPORTE DE RESUMEN ==========")
        print(f"{'Categoría':<12}{'Favoritos':>12}{'No favoritos':>15}")
        print(f"{'Familia':<12}{matriz[0, 0]:>12}{matriz[0, 1]:>15}")
        print(f"{'Trabajo':<12}{matriz[1, 0]:>12}{matriz[1, 1]:>15}")
        print(f"{'Otro':<12}{matriz[2, 0]:>12}{matriz[2, 1]:>15}")
        print(f"Total de contactos: {self.__cantidad}")


# Programa principal
def main():
    agenda1 = Agenda()

    while True:
        print("\n========== AGENDA TELEFÓNICA ==========")
        print("         TALLER DE MELAMINA")
        print("1. Registrar contacto")
        print("2. Visualizar contactos")
        print("3. Consultar contacto por nombre")
        print("4. Reporte de resumen")
        print("5. Salir")

        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                nombre = input("Nombre: ")
                telefono = input("Teléfono (10 dígitos): ")
                correo = input("Correo electrónico: ")
                categoria = input("Categoría (familia/trabajo/otro): ")
                edad = int(input("Edad: "))

                respuesta = input("¿Es favorito? (S/N): ").strip().upper()
                if respuesta == "S":
                    favorito = True
                elif respuesta == "N":
                    favorito = False
                else:
                    raise ValueError("Debe ingresar S o N")

                relacion = input("Relación (C: cliente, P: proveedor, O: otro): ")
                cotizacion = float(input("Cotización estimada en dólares (0 si no aplica): "))

                contacto = Contacto(nombre, telefono, correo, categoria,
                                    edad, favorito, relacion, cotizacion)
                agenda1.registrar_contacto(contacto)
                print("Contacto registrado correctamente")

            elif opcion == "2":
                agenda1.visualizar_contactos()

            elif opcion == "3":
                nombre = input("Ingrese el nombre completo a buscar: ")
                agenda1.consultar_contacto(nombre)

            elif opcion == "4":
                agenda1.reporte_resumen()

            elif opcion == "5":
                print("Gracias por utilizar la agenda telefónica")
                break

            else:
                print("Opción incorrecta. Seleccione del 1 al 5")

        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
