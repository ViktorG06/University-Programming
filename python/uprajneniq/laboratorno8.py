import json

# otvarqne na file
# f = open("hello.txt","w") # func za zapisvane
# f = open("hello.txt","a") # dobavq noviqt tekst v kraq i ne zamestva
# f = open("hello.txt","x") # suzdavane na file


f = open("my_file.txt","r",encoding="utf-8")
f.write(" Кир Lat")
f.close() #hubavo e da se zatvarqt fileovete, kato prikluchim operaciite s tqh, 
# za da ne se izplolzva izlishno RAM

f1 = open("my_file.txt", "r",encoding="utf-8")
content = f1.readlines()
print(content)
print(f1.read())
f1.close

fruits = ["apple\n","orange\n","strawberry\n"]
with open("my_file.txt","a+",encoding="utf-8") as f:
    f.writelines(fruits) # ochakva iterable element
    content = f.read
    print(content)

# -------------------------------------------------------------------------------- # 
# Tell - kazva ni kude se namira samiqt kursor
with open("my_file.txt","a+",encoding="utf-8") as f:
    f.write("New Line\n")
    print(f"Kursorut e: {f.tell()}")
    for line in f:
        print(line.strip())

    f.seek(5)

# -------------------------------------------------------------------------------- # 
# JSON - izpolzva se v integracii. Trqbva da se importne JSON

person = {
    "name": "Viktor",
    "age": 25,
    "city": "Sofia"
}

with open("person.json", "w") as f:
    person = json.dump(f)
    print(person)

    
# -------------------------------------------------------------------------------- # 
# Dvoichen file 

# encode by default vzima utf-8
binary_file = open("binary_file.bin","wb+")
text = "Hello123"
encoded = text.encode( ) #kodirame teksta, za da mojem da go prevurnem v binary
binary_file.write(encoded)
binary_file.seek(0)
binary_data = binary_file.read()
print(binary_data)
decoded = binary_data.decode()
print(decoded)

# -------------------------------------------------------------------------------- # 
    