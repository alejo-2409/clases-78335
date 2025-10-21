class Cliente: 

    cantidad_clientes = 0 

    def __init__(self, usuario, contraseña):
        if Cliente.contraseña_valida(contraseña):
            self.usuario = usuario
            self.contraseña = contraseña
            Cliente.cantidad_clientes += 1
        else:
           raise ValueError("La contraseña debe tener más de 4 caracteres")
          
        

    def __str__(self):
        return f"Cliente: {self.usuario}, Contraseña {self.contraseña}"
    
    def iniciar_sesion(self):
        password = input("Inserte su contraseña: ")
        if password == self.contraseña:
            print("Has iniciado la sesión")
        else:
            print("La conrtaseña es incorrecta")
    
    def comprar(self):
        print(f"{self.usuario} está comprando.")
    
    @classmethod
    def mostrar_cantidad(cls):
        print(f"Se han creado {cls.cantidad_clientes} usuarios")

    @staticmethod
    def contraseña_valida (contraseña):
        return len(contraseña) > 4
