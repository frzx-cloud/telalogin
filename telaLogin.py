import tkinter as tk 
def login():
    print("login realizado!")
    email = input_email.get()
    senha = input_senha.get()
    print("login realizado!")
    print(f"Email: {email}")
    print(f"Senha: {senha}")
app = tk.Tk()
app.title("Tela Exemplo")
app.geometry("400x300")

label_email = tk.Label(app, text="Email:")
label_email.pack(pady=5)

input_email = tk.Entry(app)
input_email.pack()

label_senha = tk.Label(app, text="Senha:")
label_senha.pack(pady=5)

input_senha = tk.Entry(app, show="*")
input_senha.pack()

btn_enviar = tk.Button(app, text="Enviar", command=login)
btn_enviar.pack()

app.mainloop()