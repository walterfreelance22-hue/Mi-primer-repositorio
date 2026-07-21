import tkinter as tk

#ventana
root = tk.Tk()
root.title("calculadora")
root.geometry("300x450")
root.resizable(False,False)
root.configure(bg="#1e1e1e")

#pantalla
entrada = tk.Entry(root, font=("Arial",24),border=0,
                        bg="#2b2b2b", fg="white", justify="right")
entrada.pack(fill="both", ipadx=8, ipady=20, padx=10, pady=10)

expresion = ""

def click(valor):
    global expresion
    expresion += str(valor)
    entrada.delete(0, tk.END)
    entrada.insert(tk.END, expresion)

def borrar():
    global expresion
    expresion = ""
    entrada.delete(0, tk.END)

def calcular():
    global expresion
    try:
        resultado = str(eval(expresion))
        entrada.delete(0, tk.END)
        entrada.insert(tk.END, resultado)
        expresion = resultado
    except:
        entrada.delete(0, tk.END)
        entrada.insert(tk.END, "error")
        expresion = ""

#frame de botones
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack()

#Botones
botoness = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "C", "+"],
]

#Crear botones y operadores
for fila in range(4):
    for col in range(4):
        texto = botoness[fila][col]
        if texto == "C":
            cmd = borrar
            color = "#f44336"
        else:
            cmd = lambda t= texto: click(t)
            color = "#333333"

        tk.Button(
            frame, text=texto, width=5, height=2,
             bg=color, fg="white", font=("arial", 14),
             command=cmd
        ) .grid(row=fila, column=col, padx=5, pady=5)

#Boton "="
tk.Button(
    frame, text="=", width=25, height=2, 
    bg="#4caf50", fg="white", font=("arial", 14),
    command=calcular
) .grid(row=4, column=0, columnspan=4, pady=5)

root.mainloop()