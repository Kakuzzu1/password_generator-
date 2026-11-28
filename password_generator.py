# generador de contraseñas cosecha propia🥷🥀

import secrets
import string

title = ("\n===PASSWORD GENERATOR===")
print(title)

username = input("Introduzca su usuario: ")
password_length = int(input("¿Cuantos caracteres quiere para su contraseña?: "))
while password_length < 8 or password_length > 24:
    print("Longitud incorrecta")
    password_length = int(input("Introduce la longitud correcta"))

print(f"Usuario: {username}\nLongitud de contraseña: {password_length} caracteres")

characters = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation

password = ""
for i in range(password_length):
    password += secrets.choice(characters)

print(f"Usuario: {username}")
print(f"Longitud de la contraseña: {password_length}")
print(f"Contraseña generada: {password}")