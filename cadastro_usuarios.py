import sqlite3
import tkinter as tk
from tkinter import messagebox

# Banco de dados
conn = sqlite3.connect("usuarios.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    email TEXT
)
""")
conn.commit()

# Funções
def cadastrar_usuario():
    nome = entry_nome.get()
    email = entry_email.get()

    if nome == "" or email == "":
        messagebox.showwarning("Erro", "Preencha todos os campos!")
        return

    cursor.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
    conn.commit()

    entry_nome.delete(0, tk.END)
    entry_email.delete(0, tk.END)

    listar_usuarios()

def listar_usuarios():
    lista.delete(0, tk.END)
    cursor.execute("SELECT * FROM usuarios")
    for usuario in cursor.fetchall():
        lista.insert(tk.END, f"{usuario[0]} - {usuario[1]} | {usuario[2]}")

def remover_usuario():
    selecionado = lista.get(tk.ACTIVE)

    if not selecionado:
        return

    id_usuario = selecionado.split(" - ")[0]

    cursor.execute("DELETE FROM usuarios WHERE id = ?", (id_usuario,))
    conn.commit()

    listar_usuarios()

# Interface
janela = tk.Tk()
janela.title("Cadastro de Usuários")

tk.Label(janela, text="Nome").pack()
entry_nome = tk.Entry(janela)
entry_nome.pack()

tk.Label(janela, text="Email").pack()
entry_email = tk.Entry(janela)
entry_email.pack()

tk.Button(janela, text="Cadastrar", command=cadastrar_usuario).pack()
tk.Button(janela, text="Listar", command=listar_usuarios).pack()
tk.Button(janela, text="Remover", command=remover_usuario).pack()

lista = tk.Listbox(janela, width=60)
lista.pack()

janela.mainloop()
