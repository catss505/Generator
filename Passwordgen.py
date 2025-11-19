import random

caracters = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
print("Introduzca la longitud de su contraseña deseada:")
length = int(input(""))
password = ""
for i in range(length):
    password += random.choice (caracters)

print("tu contraseña es:")
print(password)
