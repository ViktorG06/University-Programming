import tkinter as tk

#1, 1
# def fib():
#     n1 = n2 = 1
#     print(n1,n2,end=" ")
#     for i in range(10-2):
#         n1,n2 = n1+n2,n1
#         print(n1,end=" ")
#     print()

# def fib1(n):
#     n1 = n2 = 1
#     for i in range(n):
#         print(n2,end=" ")
#         n1,n2 = n1+n2,n1
#     print()

# def fib2(limit):
#     n1 = n2 = 1
#     while(n2 <= limit):
#         n1,n2 = n1+n2,n1
#         print(n2, end=" ")

# def fiblist1(count):
#     n1 = n2 = 1
#     fiblist = []
#     while(n2 <= count):
#         n1,n2 = n1+n2,n1
#         print(n2, end=" ")

# def fiblist2(limit):
#     n1 = n2 = 1
#     fiblist = []
#     while(n2 <= limit):
#         n1,n2 = n1+n2,n1
#         print(n2, end=" ")

# def fib222:

# fib()
# fib1(20)
# fib1(25)
# print(type(fib), fib, fib())
# fib2(100)
# fib2(13)
# print(fiblist1(10))
# print(fiblist2(100))
# print(fib222())
# print(fib222(10))

#Конвертиране на лев в евро
def BGNtoEUR(bgn):
    return round(bgn/1.95583, 2)

def BGNtoEURGUI():
    value = float(inputText.get()) #връща съдържанието на съответната контрола
    outputText.config(state="normal")
    outputText.delete(0,tk.END)
    outputText.insert(0,str(round(value/1.95583,2)))
    outputText.config(state="readonly")
    

if __name__ == "__main__":
    # print("%g"%BGNtoEUR(104))  <- No fucking clue what this does
    # print(f"100 BGN = {BGNtoEUR(100)} EUR")
    # inputValue = int(input("BGN = "))
    # print(f"{inputValue} BGN = {BGNtoEUR(inputValue)} EUR")
    # print(f"100 BGN = {BGNtoEUR()} \N{EURO SIGN}")
    window = tk.Tk()
    window.title("BGN to EU")
    window.resizable(width=False,height=False) # Забранява resize-ването на прозореца
    window.minsize(width=400,height=100) # Не всички параметри се предават по този начин. Ключово задаване на елементи

    inputLabel = tk.Label(text="BGN")
    inputLabel.grid(row=0,column=1,padx=10,pady=10)
    inputText = tk.Entry() # Едноредово поле за вкарване на информация
    inputText.grid(row=0,column=2,padx=10,pady=10)
    inputText.bind("<Return>", lambda event: convert.invoke()) #На какъв клавиш да се закачим
    inputText.focus()

    convert = tk.Button(text="Convert",command=BGNtoEURGUI)
    convert.grid(row=0,column=3,padx=10,pady=10) # По подразбиране pad e 1
    
    outputLabel = tk.Label(text="EUR")
    outputLabel.grid(row=1,column=0,padx=10,pady=10)
    outputText = tk.Entry(state="readonly")
    outputText.grid(row=1,column=1,padx=10,pady=10)
    
    window.mainloop()