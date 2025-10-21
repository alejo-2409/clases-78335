print ("Este va a ser tu promedio" )
nota_1 = int(input("Ingrese su primer nota: "))
nota_2 = int(input("Ingrese su segunda nota: "))             
nota_3 = int(input("Ingrese su tercera nota: "))

nota_1_ponderada = nota_1 * 0.2
nota_2_ponderada = nota_2 * 0.3
nota_3_ponderada = nota_3 * 0.5


nota_final = (nota_1_ponderada + nota_2_ponderada + nota_3_ponderada)

print (f"Esta es tu nota final {nota_final}")