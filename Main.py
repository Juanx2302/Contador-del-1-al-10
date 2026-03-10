
# 1. Pedirle al usuario que ingrese su nombre

nombre_usuario = input("Hola, como estás? Por favor, digame cual es su nombre: ")

# 2. Pedirle al usuario que ingrese un número

numero_usuario = int(input(f"Hola {nombre_usuario}, por favor ingrese un número entero a su propio gusto: "))

# este entra de agregado --------------------------------------------------------------

numero_usuario_2 = float(input("Hola " + nombre_usuario + ", por favor ingrese un número decimal a su propio gusto: "))

# --------------------------------------------------------------------------------------

# 3. Recorrer los números del 1 al 10

for numero_progresivo in range(1, 11):

    resultado = numero_usuario * numero_progresivo

    print(f"{numero_usuario} x {numero_progresivo} = {resultado}")
    
# 4. Agradecerle por terminar el programa

print(f"Gracias por quedarte hasta el final {nombre_usuario}, espero que te hayas divertido con el programa. En otro momento haremos uso del {numero_usuario_2}. Hasta la próxima!")