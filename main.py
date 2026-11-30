import tkinter as tk
from PIL import Image, ImageTk
import customtkinter as ctk

window = tk.Tk()
window.title("HelpYouOut - Assist. Técnica")
window.geometry("1920x1080")

img = Image.open("Untitled458_20261126150943.png")
img.thumbnail((200, 100)) 
foto = ImageTk.PhotoImage(img)

# Quadrado / caixa principal que agrupa tudo
# quadrado = tk.Frame(
#     window,
#     bg="#ececec",
#     padx=28,
#     pady=24,
#     highlightthickness=2,
#     highlightbackground="#334155",
#     highlightcolor="#334155",
# )
label = tk.Label(window, image=foto)
label.pack(pady=5)

quadrado = ctk.CTkFrame(
    window,
    fg_color="white",
    corner_radius=24,      # intensidade do arredondamento
    border_width=2,        # espessura da borda (0 para sem borda)
    border_color="#334155",
    width=480,
    height=340,
)
quadrado.pack(padx=30, pady=30)
quadrado.pack_propagate(False)

    # Centraliza a caixa na janela com um padding (espaçamento) em volta :)

label2 = tk.Label(
    quadrado,
    text="Nova Ordem de Serviço﹕",
    font=("Georgia", 20, "bold"),
    fg="darkblue",
    bg="white"
)
label2.pack(pady=(15, 10))

# Contêiner para organizar o formulário em linhas e colunas e manter mais organizadinho (um container?!?)
frForm = tk.Frame(quadrado, bg="white")
frForm.pack(pady=10)

lbCliente = tk.Label(frForm, text="Cliente:", font=("Arial", 12, "bold"), bg="white")
lbCliente.grid(row=0, column=0, padx=(0, 8), pady=5, sticky="e")

enCliente = tk.Entry(frForm, width=30, font=("Arial", 11), bg="#F0F8FF")
enCliente.grid(row=0, column=1, pady=5, sticky="e")

lbTelefone = tk.Label(frForm, text="Telefone:", font=("Arial", 12, "bold"), bg="white")
lbTelefone.grid(row=1, column=0, padx=(0, 8), pady=5, sticky="e")

enTelefone = tk.Entry(frForm, width=30, font=("Arial", 11), bg="#F0F8FF")
enTelefone.grid(row=1, column=1, pady=5, sticky="e")

lbEquip = tk.Label(frForm, text="Equipamento:", font=("Arial", 12, "bold"), bg="white")
lbEquip.grid(row=2, column=0, padx=(0, 8), pady=5, sticky="e")

enEquip = tk.Entry(frForm, width=30, font=("Arial", 11), bg="#F0F8FF")
enEquip.grid(row=2, column=1, pady=5, sticky="e")

lbMarca = tk.Label(frForm, text="Marca/Modelo:", font=("Arial", 12, "bold"), bg="white")
lbMarca.grid(row=3, column=0, padx=(0, 8), pady=5, sticky="e")

enMarca = tk.Entry(frForm, width=30, font=("Arial", 11), bg="#F0F8FF")
enMarca.grid(row=3, column=1, pady=5, sticky="e")

lbValor = tk.Label(frForm, text="Valor:", font=("Arial", 12, "bold"), bg="white")
lbValor.grid(row=4, column=0, padx=(0, 8), pady=5, sticky="e")

enValor = tk.Entry(frForm, width=30, font=("Arial", 11), bg="#F0F8FF")
enValor.grid(row=4, column=1, pady=5, sticky="e")

lbProblema = tk.Label(frForm, text="Problema:", font=("Arial", 12, "bold"), bg="white")
lbProblema.grid(row=5, column=0, padx=(0, 8), pady=5, sticky="e")

enProblema = tk.Entry(frForm, width=30, font=("Arial", 11), bg="#F0F8FF")
enProblema.grid(row=5, column=1, pady=5, sticky="e")

lbSituacao = tk.Label(quadrado, text="Situação Inicial: Pendente", font=("Georgia", 12), width=30, bg="white")

lbSituacao.pack(pady=(15, 10))

def cadastrar():
    cliente = enCliente.get().strip()
    telefone = enTelefone.get().strip()
    intTele = int(telefone)
    equipamento = enEquip.get().strip()
    marca_modelo = enMarca.get().strip()
    valor = enValor.get().strip()
    flValor = float(valor)
    problema = enProblema.get().strip()
    situacao = "Pendente"
    print({
        "cliente": cliente,
        "telefone": telefone,
        "equipamento": equipamento,
        "marca_modelo": marca_modelo,
        "valor": valor,
        "problema": problema,
        "situacao": situacao,
})


btCadastrar = tk.Button(
    window,
    text="Cadastrar OS",
    fg="darkblue",
    font="Georgia",
    command=cadastrar
)
btCadastrar.pack(pady=(15, 10))

window.mainloop()