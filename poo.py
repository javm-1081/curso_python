class Estudiante:

    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad 
    
    def info (self):
        print(f"Nombre: {self.nombre}")
        print(f"Apellido: {self.apellido}")
        print(f"Edad: {self.edad}")

Javier = Estudiante ("Javier", "Medina", 18)
Alejandro = Estudiante ("Alejandro", "Martínez", 16)

Javier.info()
Alejandro.info()

class Universitario(Estudiante):
    def __init__(self, nombre, apellido, edad, carrera):
        super().__init__(nombre, apellido, edad)
        self.carrera = carrera

    def info(self):
        super().info()
        print(f"Carrera: {self.carrera}")
    


    
