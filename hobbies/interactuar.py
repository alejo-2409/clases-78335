# import hobbies


class Hobbies:
    def __init__ (self, ruta_del_archivo:str = "./miHobbieFavorito.txt"):
        self.ruta_del_archivo = ruta_del_archivo
        self.hobbies = []

    def agregar_hobbie(self, hobbie):
        #VALIDACIONES
        if len(hobbie) > 2 and not hobbie.isnumeric():
            self.hobbies.append(hobbie)
        else:
            print("EL hobbie ingresado no es válido")    
        

    def ingresar_hobbies(self, cantidad_hobbies: int = 3):
        for i in range(cantidad_hobbies):
            hobbie = input("Tu hobbie es: ")
            self.agregar_hobbie(hobbie)

    def subir_a_archivo(self):
        with open(self.ruta_del_archivo,"w+", encoding= "utf-8") as file:
            for hobbie in self.hobbies:
             file.write(f"{hobbie}\n")