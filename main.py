# Proyecto POO - Ejemplo Simple
# Demuestra: Abstracción, Encapsulamiento, Herencia y Polimorfismo

class Persona:
    def __init__(self, nombre, edad):
        self._nombre = nombre     # Encapsulamiento
        self._edad = edad

    def mostrar_info(self):
        print(f"Nombre: {self._nombre}, Edad: {self._edad}")


class Estudiante(Persona):  # Herencia
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)
        self.carrera = carrera

    def mostrar_info(self):  # Polimorfismo
        print(f"Estudiante: {self._nombre}, Carrera: {self.carrera}")


class Profesor(Persona):  # Herencia
    def __init__(self, nombre, edad, materia):
        super().__init__(nombre, edad)
        self.materia = materia

    def mostrar_info(self):  # Polimorfismo
        print(f"Profesor: {self._nombre}, Materia: {self.materia}")


# Programa principal
persona1 = Estudiante("Ana", 20, "Ingeniería")
persona2 = Profesor("Carlos", 45, "Programación")

lista_personas = [persona1, persona2]

for persona in lista_personas:
    persona.mostrar_info()
