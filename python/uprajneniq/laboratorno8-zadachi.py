# Zad 1
f = open("hello.txt","r",encoding="utf-8")
print(f.read())
f.close()

# Zad 2
word_count = 0

with open("hello.txt","a+",encoding="utf-8") as f1:
    for line in f1:
        print(line)

    for line in f1:
        split_line = line.splitlines()
        if "\n" in split_line:
            word_count += 1
    print(word_count)

# Zad 3
user_input = str(input())

f3 = open("log.txt","x",encoding="utf-8")
f3.write(user_input)

# Zad 4

with open("data.txt","r+",encoding="utf-8") as f3:
    for line in f3:
        find_python = line.split()