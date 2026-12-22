import tkinter as tk
import customtkinter as ctk
from argon2 import PasswordHasher
from datetime import datetime

class Criptografia:
    def __init__(self):
        self.ph=PasswordHasher()

    def Criar_Hash(self,senha):
        try:
            return self.ph.hash(senha)
        except Exception:
            return False
    
    def Verficar_Hash(self,hash_senha,senha):
        try:
            return self.ph.verify(hash_senha, senha)
        except Exception:
            return False

class Gerardor_matricula:
    
    def __init__(self,banco):
        self.banco=banco

    def gerar_matricula(self):
        try:
            ano = datetime.now().year
            self.banco.bloqueio()

            resultado = self.banco.buscar_one(
                "SELECT ultimo_numero FROM CONTADOR_MATRICULA WHERE ano = ?",
            (ano,)
            )

            if resultado is None:
                 numero = 1
                 self.banco.executar(
                    "INSERT INTO contador_matricula VALUES (?, ?)",
                    (ano, numero)
            )
            else:
                numero = resultado[0] + 1
                self.banco.executar(
                    "UPDATE contador_matricula SET ultimo_numero = ? WHERE ano = ?",
                    (numero, ano)
            )

            return f"{ano}-{numero:06d}"  
        except:
            self.banco.desfazer()
            return False    

class AreaRolavel:
    def __init__(self, janela, fg_color=None, width=None, height=None):
        kwargs = {}
        if fg_color is not None:
            kwargs["fg_color"] = fg_color
        if width is not None:
            kwargs["width"] = width
        if height is not None:
            kwargs["height"] = height

        # Equivalente ao Canvas + Scrollbar + frame_interno
        self.frame_rolavel = ctk.CTkScrollableFrame(janela, **kwargs)
        self.frame_rolavel.pack(fill="both", expand=True)

        # Alias caso queira manter compatibilidade com o nome antigo
        