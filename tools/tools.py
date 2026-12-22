import tkinter as tk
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
    
    def __init__(self, janela):

        # Área que permite visualizar conteúdo maior que o espaço disponível
        self.canvas = tk.Canvas(janela)

        # Barra responsável pela rolagem vertical
        self.scrollbar = tk.Scrollbar(
            janela,
            orient="vertical",
            command=self.canvas.yview
        )

         # Conecta a barra de rolagem ao Canvas
        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        # Posiciona os dois widgets dentro do parent
        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        # Frame que receberá os widgets das telas
        self.frame_interno = tk.Frame(self.canvas)

        # Identificador do objeto window que o Canvas criou
        self.id_janela = self.canvas.create_window(
            (0, 0),
            window=self.frame_interno,
            anchor="nw"
        )

         # Atualiza a região de rolagem quando o conteúdo aumenta ou diminui
        self.frame_interno.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        # Sincroniza a largura do Frame com o Canvas
        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfigure(
                self.id_janela,
                width=e.width
    )
)