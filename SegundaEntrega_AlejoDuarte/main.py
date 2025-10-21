from cliente import Cliente


cliente1 = Cliente("alejo@mail.com", "Contraseña123")
print(cliente1)
cliente1.comprar()

try:
    cliente2 = Cliente("juan@mail.com", "123")
    print(cliente2)
except ValueError as e:
    print(f"Error al crear el cliente: {e}")

cliente3 = Cliente ("maria@mail.com", "123456")

cliente3.iniciar_sesion()

Cliente.mostrar_cantidad()