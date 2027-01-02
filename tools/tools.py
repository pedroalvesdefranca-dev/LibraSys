import tkinter as tk
import customtkinter as ctk
from argon2 import PasswordHasher
from datetime import datetime
from PIL import Image
from collections import OrderedDict
from rapidfuzz import process, fuzz, utils

class Criptografia:
    def __init__(self):
        self.ph=PasswordHasher()

    def criar_hash(self,senha):
        try:
            return self.ph.hash(senha)
        except Exception:
            return False
    
    def verificar_hash(self,hash_senha,senha):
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

class GerenciadorImagens:

    def carregar_imagem(self, caminho):
        with Image.open(caminho) as imagem:
            return imagem.convert("RGB").copy()

    def redimensionar(self, imagem, tamanho):
        return imagem.resize(
            tamanho,
            Image.Resampling.LANCZOS
        )

    def criar_miniatura(self, imagem, tamanho=(150,210)):
        miniatura = imagem.copy()
        miniatura.thumbnail(
            tamanho,
            Image.Resampling.LANCZOS
        )
        return miniatura    

    def converter_formato(self, caminho, destino):
        with Image.open(caminho) as imagem:
            imagem.convert("RGB").save(destino, format="PNG")



class CacheImagens:

    def __init__(self, capacidade=50):
        self.capacidade = capacidade
        self.cache = OrderedDict()

    def obter(self, chave):
        if chave not in self.cache:
            return None

        self.cache.move_to_end(chave)
        return self.cache[chave]

    def armazenar(self, chave, imagem):
        if chave in self.cache:
            self.cache.move_to_end(chave)

        self.cache[chave] = imagem

        if len(self.cache) > self.capacidade:
            self.cache.popitem(last=False)

    def limpar(self):
        self.cache.clear()    

class MatcherService:
    def __init__(self):
        self.matcher = None
        
    def construir_matcher(self,acervo):
        self.matcher = process.Matcher(
            acervo,
            scorer=fuzz.WRatio,
            processor=utils.default_process
        )
    
    def buscar(self, termo, limite=5, nota_minima=60):

        if self.matcher is None or not termo.strip():
            return []

        resultado = self.matcher.topk([termo], k=limite, score_cutoff=nota_minima)

        if resultado.indices.size == 0:
            return []
        
        return resultado.indices.tolist()   

class Regras_de_Validacao_Dados:
    def __init__(self):
        pass

    def verificar_nome(self,nome):
        nome = nome.split()
        
        if not nome:
            return False
        
        for n in nome:
            if not n.isalpha():
                return False
        return True    
    
    def verificar_sobrenome(self,sobrenome):
        sobrenome=sobrenome.split()
        
        if not sobrenome:
            return False
        
        for nome in sobrenome:
            if not nome.isalpha():
                return False
        return True    
    
    def verificar_celular(self,numero):
        caracteres_indesejados=str.maketrans("",""," ()-")
        numero_limpo=numero.translate(caracteres_indesejados)
        if numero_limpo.isdigit():
            if len(numero_limpo)==11:
                return True
            else:
                return False
        else:
            return False    
    
    def verificar_senha(self,senha):
        if len(senha)>=6 :
            return True
        else:
            return False
        
    def verificar_senha_repetida(self,senha,senha_repetida):
        return senha_repetida==senha   
        
    def verificar_email(self,email):
        if "@" in email:
            return True
        else:
            return False
                 