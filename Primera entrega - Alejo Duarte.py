# Primera entrega - Alejo Duarte

usuarios_contraseñas = {
    "Alejo": "Alejo24",
    "Juan":"Juan81"

}

while True:
    opciones = ("""
    MENU
    1.Login
    2.Mostrar usuarios disponibles
    3.Grabar usuario y contraseña
    """)
    
    if opciones == 1:
         usuario = input("Ingrese su usuario: ").lower
         contraseña = input("Ingrese su contraseña: ").lower
         if usuario and contraseña in usuarios_contraseñas:
              print("Has iniciado sesión correctamente")
         else:
              ("Usuario y/o contraseña incorrectos")