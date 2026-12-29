"""
name = input("Enter your name: ")

print ("Hello ")
print (name)

# starten van nieuwe lijn

print ("H\ne\nl\nl\no ")

# Ask the user for their name
name = input("What's your name? ")
print("hello,", end="")
print(name)

# Aanhalingstekens gebruiken of enkele haakjes

print ( "Dag 'goede' vriend")
print ( "Dag \"goede\" vriend")

name = input("What's your name? ")
print(f"hello, {name}")

# Spaties voor de naam verdwijnen.
name = input("Enter your name: ")
name = name.strip()
print (f"hello, {name}")

# Maakt er een hoofdletter van.
name = input("Enter your name? : ")
name = name.strip()
name = name.title()
print(f"hello, {name}")

# Kan ook in 1 lijn achter elkaar
name = input("Enter your name?: ")
name = name.strip().title()
print(f"hello, {name}")

# of nog korter
name = input("Enter your name: ").strip().title()
print(f"hello, {name}")

# gewone berekening
x = 1
y = 2
z = x + y

print(z)

# twee strings optellen
x = input("what's x? :")
y = input("what's y? :")
z = x + y
print(z)

x = input("What's x? ")
y = input("What's y? ")
z = int(x) + int(y)

print(z)

x = int(input("What's x? "))
y = int(input("What's y? "))

print(x + y)

x = float(input("What's x? "))
y = float(input("What's y? "))

print(x + y)
"""
print ("Gestopt bij fload")
