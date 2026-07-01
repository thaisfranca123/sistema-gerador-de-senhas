import customtkinter as ctk
import tkinter.messagebox as messagebox

from gerador_senhas.senhas import (
    gerar_senha_normal,
    gerar_senha_preferencial,
    gerar_senha_retirada,
    mostrar_historico,
    reiniciar_sistema
)


def gerar_normal():
    nova_senha = gerar_senha_normal()
    senha.configure(text=nova_senha)


def gerar_preferencial():
    nova_senha = gerar_senha_preferencial()
    senha.configure(text=nova_senha)


def gerar_retirada():
    nova_senha = gerar_senha_retirada()
    senha.configure(text=nova_senha)


def historico():
    lista = mostrar_historico()

    janela_historico = ctk.CTkToplevel(app)
    janela_historico.title("Histórico de Senhas")
    janela_historico.geometry("350x400")
    janela_historico.resizable(False, False)

    titulo = ctk.CTkLabel(
        janela_historico,
        text="Histórico de Senhas",
        font=("Arial", 20, "bold")
    )
    titulo.pack(pady=15)

    if not lista:
        mensagem = ctk.CTkLabel(
            janela_historico,
            text="Nenhuma senha foi gerada."
        )
        mensagem.pack(pady=20)

    else:
        caixa = ctk.CTkTextbox(
            janela_historico,
            width=300,
            height=250
        )
        caixa.pack(pady=10)

        for item in lista:
            linha = f"{item['senha']} - {item['tipo']} - {item['hora']}\n"
            caixa.insert("end", linha)

        caixa.configure(state="disabled")


def reiniciar():
    reiniciar_sistema()
    senha.configure(text="---")
    
    
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Gerador de Senhas")
app.geometry("500x550")
app.resizable(False, False)

titulo = ctk.CTkLabel(
    app,
    text="GERADOR DE SENHAS",
    font=("Arial", 28, "bold")
)
titulo.pack(pady=(30, 10))

subtitulo = ctk.CTkLabel(
    app,
    text="ÚLTIMA SENHA GERADA",
    font=("Arial", 16)
)
subtitulo.pack()

senha = ctk.CTkLabel(
    app,
    text="---",
    font=("Arial", 42, "bold"),
    text_color="#2563EB"
)
senha.pack(pady=20)

btn_normal = ctk.CTkButton(
    app,
    text="Normal",
    width=250,
    command=gerar_normal
)

btn_normal.pack(pady=8)

btn_preferencial = ctk.CTkButton(
    app,
    text="Preferencial",
    width=250,
    command=gerar_preferencial
)

btn_preferencial.pack(pady=8)

btn_retirada = ctk.CTkButton(
    app,
    text="Retirada",
    width=250,
    command=gerar_retirada
)

btn_retirada.pack(pady=8)

btn_hist = ctk.CTkButton(
    app,
    text="Histórico",
    width=250,
    command=historico
)

btn_hist.pack(pady=20)

btn_reset = ctk.CTkButton(
    app,
    text="Reiniciar",
    width=250,
    fg_color="#DC2626",
    hover_color="#B91C1C",
    command=reiniciar
)

btn_reset.pack()

app.mainloop()