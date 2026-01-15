# Създаване и повикване на функция
def hello():
    print("Hello, world!")

hello()

# Return - връща данните обратно в кода
def get_greeting():
    return "Hello from a function"

message = get_greeting() # Не забравяй скобите! Те казват да се вземе стойността на функцията
print(message)
# Може и директно да се викне функцията
print(get_greeting())

# ! Ако функцията няма return statement, значе тя връща None по подразбиране

# Pass - тъй като функцията не може да бъде празна
def my_function():
    pass
# pass се ползва при изграждане на структурата, преди да се обърне внимание на детайлите

# Аргументи - информацията може да бъде включена във функциите чрез АРГУМЕНТИ. 
# Те се въвеждат в скобите. ТЕ СА САМАТА СТОЙНОСТ НА АРГУМЕНТИТЕ
def my_function(fname):
    print(fname + " Iliev")

my_function("Ivo") 
my_function("Mitko")
my_function("Teodor")

# Параметри - променливата, която се включва в скобите.
# Как се различават?
def my_function(name): # parameter
    print(f"Hello, {name}")

my_function("Emil") # argument

# Функции с няколко аргумента.
def my_function(fname, lname):
    print(fname + " " + lname)

my_function("Viktor","Goranov") # Щом не се зададе към коя променлива 
                                # конкретно се отнася, се следва реда на последователност


# You can assign default values to parameters. If the function is called without an argument, it uses the default value
def my_function(name="friend"):
    print("Hello,", name)

my_function() # friend e default стойност (или стойност по подразбиране) на name
my_function("Ivan")

# You can send arguments with the key = value syntax.
def my_function(name, pet):
    print(f"My name is {name}. This is my pet {pet}")

my_function(name="Viktor",pet="dragon")
# Могат и да се въвеждат стойности чрез конзолата
# my_function(name = str(input()), pet = str(input()))

# When you call a function with arguments without using keywords, they are called positional arguments.
# Positional arguments must be in the correct order

def my_function(animal, name, age):
    print(f"I have a {age} year old {animal} named {name}")

my_function("cat",age = 11, name = "Tisho")

# Аргументите могат да са от всякакъв тип данни, включително и масиви
def my_function(person):
    print("Name:", person["name"])
    print("Age:", person["age"])
my_person = {"name": "emil", "age": 50}
my_function(my_person)

# returning values
def my_function(x, y):
    return x + y

result = my_function(3, 5)
print(result)

# returning lists
def my_function():
    return ["apple", "orange", "cherry"]
fruit = my_function()
print(fruit[0])
print(fruit[1])
print(fruit[2])

# Positional-only arguments (, /)
def my_function(name, age, /):
    print(f"My name is {name} and im {age}")
my_function("Viktor","19")

# Keyword-only arguments (, *)
def my_function(*,name, age):
    print(f"My name is {name} and I'm {age} years old")
my_function(age="16", name="Ivan")

# Arbitrary Arguments - *args
# If you do not know how many arguments will be passed into your function, add a * before the parameter name.
# This way, the function will receive a tuple of arguments and can access the items accordingly
def my_function(*kids):
    print(f"The youngest child is {kids[2]}")
my_function("Kevin","Ivanka","Lubomira")


# What is *args?
# The *args parameter allows a function to accept any number of positional arguments.
# Inside the function, args becomes a tuple containing all the passed arguments:

def my_function(*args):
    print("Type:", type(args))
    print("First argument:", args[0])
    print("Second argument:", args[1])
    print("All arguments:", args)

my_function("Emil", "Tobias", "Linus")

    