import tkinter as tk
from tkinter import messagebox

from models.estacionamento import Estacionamento
from models.veiculo import Veiculo

estacionamento = Estacionamento()


# ---------------- FUNÇÕES ---------------- #

def registrar_entrada():
    proprietario = entry_proprietario.get()
    placa = entry_placa.get()
    cor = entry_cor.get()
    tipo = entry_tipo.get()

    if not placa:
        messagebox.showerror("Erro", "Placa é obrigatória!")
        return

    veiculo = Veiculo(placa, proprietario, tipo, cor)
    estacionamento.registrar_veiculo(veiculo)

    messagebox.showinfo("Sucesso", "Veículo registrado!")
    limpar_campos()


def registrar_saida():
    placa = entry_placa.get()

    if not placa:
        messagebox.showerror("Erro", "Informe a placa!")
        return

    veiculo_encontrado = None

    for v in estacionamento.veiculos:
        if v.placa == placa:
            veiculo_encontrado = v
            break

    if not veiculo_encontrado:
        messagebox.showerror("Erro", "Veículo não encontrado!")
        return

    from datetime import datetime

    veiculo_encontrado.hora_saida = datetime.now()

    minutos, valor = estacionamento.calcular_valor(
        veiculo_encontrado.hora_entrada,
        veiculo_encontrado.hora_saida
    )

    estacionamento.faturamento += valor
    estacionamento.veiculos.remove(veiculo_encontrado)

    messagebox.showinfo(
        "Saída registrada",
        f"Tempo: {int(minutos)} min\nValor: R$ {valor:.2f}"
    )

    limpar_campos()


def mostrar_veiculos():
    lista.delete(0, tk.END)

    for v in estacionamento.veiculos:
        texto = f"{v.placa} | {v.proprietario} | {v.tipo_veiculo} | {v.cor}"
        lista.insert(tk.END, texto)


def mostrar_faturamento():
    messagebox.showinfo(
        "Faturamento",
        f"Total: R$ {estacionamento.faturamento:.2f}"
    )


def limpar_campos():
    entry_proprietario.delete(0, tk.END)
    entry_placa.delete(0, tk.END)
    entry_cor.delete(0, tk.END)
    entry_tipo.delete(0, tk.END)


# ---------------- INTERFACE ---------------- #

janela = tk.Tk()
janela.title("Estacionamento Unicesumar")
janela.geometry("500x500")

# Título
titulo = tk.Label(janela, text="Sistema de Estacionamento", font=("Arial", 16))
titulo.pack(pady=10)

# Campos
tk.Label(janela, text="Proprietário").pack()
entry_proprietario = tk.Entry(janela)
entry_proprietario.pack()

tk.Label(janela, text="Placa").pack()
entry_placa = tk.Entry(janela)
entry_placa.pack()

tk.Label(janela, text="Cor").pack()
entry_cor = tk.Entry(janela)
entry_cor.pack()

tk.Label(janela, text="Tipo de Veículo").pack()
entry_tipo = tk.Entry(janela)
entry_tipo.pack()

# Botões
tk.Button(janela, text="Registrar Entrada", command=registrar_entrada, bg="green", fg="white").pack(pady=5)

tk.Button(janela, text="Registrar Saída", command=registrar_saida, bg="red", fg="white").pack(pady=5)

tk.Button(janela, text="Mostrar Veículos", command=mostrar_veiculos).pack(pady=5)

tk.Button(janela, text="Faturamento", command=mostrar_faturamento).pack(pady=5)

# Lista de veículos
lista = tk.Listbox(janela, width=60)
lista.pack(pady=10)

# Rodar app
janela.mainloop()
