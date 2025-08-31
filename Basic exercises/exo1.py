import array
import inspect

print("Espace du nom du module array")
for nom in dir(array):
    print(nom)

print("\nDetails espaces de noms\n")    
for nom, obj in inspect.getmembers(array):
    print(f"{nom} : {type(obj)}")
    