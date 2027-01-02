import customtkinter as ctk
from tools.tools import GerenciadorImagens
from tools.tools import CacheImagens
from pathlib import PureWindowsPath, Path

class Acervo_View:
    def __init__(self,janela,service=None):
        self.frame = ctk.CTkFrame(janela)
        self.service = service
        self.imagem = GerenciadorImagens()
        self.janela_detalhes = None
        self.janela_dicionario_informacoes = {}
        self.largura_card = 150
        self.gap = 30
        self.resize_job = None
        self.ultima_largura = None
        self.colunas_atuais = None
        self.ativa = False
        self.lista_widgets_livros = []
        self.frame.bind("<Configure>",self.configurar)
        self.criar_widgets()

    def criar_widgets(self):
        self.criar_widget_saudacao()
        self.criar_widget_acervo()
    
    def criar_widget_saudacao(self):
            self.frame_saudacao = ctk.CTkFrame(
                self.frame,
                fg_color="#172554",
                corner_radius=12
            )
            self.frame_saudacao.pack(fill="x", padx=20, pady=15)
                  
            titulo = ctk.CTkLabel(
                self.frame_saudacao,
                text="Acervo",
                text_color="white",
                font=("Arial", 24, "bold")
            )  
            titulo.pack(anchor="w", padx=20, pady=(20, 5))

            subtitulo = ctk.CTkLabel(
                self.frame_saudacao,
                text="Consulte os Livros Diponíveis",
                text_color="#DBEAFE"
            )      
            subtitulo.pack(anchor="w", padx=20, pady=(0, 20))
    
    def criar_widget_acervo(self):
        self.barra_busca = ctk.CTkEntry(
            self.frame,
            placeholder_text="Busque por Títulos de livros")
                
        self.area_imagens = ctk.CTkScrollableFrame(
            self.frame,
            height=200
            )
        
        self.barra_busca.pack(anchor="w",fill="x", padx=20,pady=10)
        self.area_imagens.pack(fill="both", expand=True,padx=10,pady=10)
        self.exibir_livros()
                
    def mostrar(self):
        self.ativa = True
        self.frame.pack(fill="both",expand=True)

    def ocultar(self):
        self.ativa = False
        self.frame.pack_forget()   

    def exibir_livros(self):
        
        pasta = Path(__file__).resolve().parent.parent.parent / "assets/capas"
        imagens = list(pasta.glob("*.jpg"))
        for  caminho in imagens:
            
            nome_arquivo = PureWindowsPath(caminho).name
            imagem = self.imagem.carregar_imagem(caminho)
            imagem = self.imagem.criar_miniatura(imagem)

            foto = ctk.CTkImage(
                light_image=imagem,
                size=(150, 210)
            )

            label = ctk.CTkLabel(
                self.area_imagens,
                image=foto,
                text=""
            )

            label.image = foto
            label.bind("<Button-1>", lambda event, arquivo=nome_arquivo: self.abrir_detalhes(arquivo))
            self.lista_widgets_livros.append(label)
            
    def configurar(self,event):
        print(self.ativa)
        if not self.ativa:
            return
        #if event.widget is not self.frame:
         #   print("cv")
          #  return
        if event.width <= 1 or event.width == self.ultima_largura:
            print("abcv")
            return
        
        print("Configure:", event.width)
        self.ultima_largura = event.width

        if self.resize_job is not None:
            self.frame.after_cancel(self.resize_job)

        self.resize_job = self.frame.after(150, self.reorganizar_imagens)
               
    def reorganizar_imagens(self):
        if len(self.lista_widgets_livros)==0:
            return
        
        largura_util = max(self.area_imagens.winfo_width() - self.gap, self.largura_card)
        colunas = max(1, largura_util // (self.largura_card + self.gap))
        self.resize_job = None
        print("Largura do frame:", self.frame.winfo_width())
        print("Largura da área:", self.area_imagens.winfo_width())
        if colunas == self.colunas_atuais:
            return

        self.colunas_atuais = colunas

        for idx, card in enumerate(self.lista_widgets_livros):
            linha = idx // colunas
            coluna = idx % colunas
            card.grid(row=linha, column=coluna, padx=self.gap // 2, pady=self.gap // 2)

    def abrir_detalhes(self, livro):
        if self.janela_detalhes is not None and self.janela_detalhes.winfo_exists():
            self.atualizar_detalhes(livro)
        # Traz para frente na pilha de janelas e foca
            self.janela_detalhes.lift()
            self.janela_detalhes.focus_force()
            self.janela_detalhes.attributes("-topmost", True)
            self.janela_detalhes.after(100, lambda: self.janela_detalhes.attributes("-topmost", False))
            return

        self.janela_detalhes = ctk.CTkToplevel(self.frame)
        self.janela_detalhes.title("Detalhes do livro")
        self.janela_detalhes.geometry("500x400")
        
        # Mantém a janela de detalhes sempre acima da janela principal, sem bloquear cliques
        # SEM remover os botões de maximizar/minimizar
        self.janela_detalhes.attributes("-topmost", True)
        
        self.criar_conteudo_detalhes(livro)        
        self.janela_detalhes.after(100, lambda: self.janela_detalhes.attributes("-topmost", False))
        self.janela_detalhes.after(100, self.janela_detalhes.focus_force)

    def criar_conteudo_detalhes(self,livro):
            self.janela_dicionario_informacoes["caminho"] = livro
            self.texto = ctk.CTkLabel(self.janela_detalhes,text=f"{self.janela_dicionario_informacoes['caminho']}")
            self.texto.pack()
    
    def atualizar_detalhes(self,livro):
        print(livro)
        self.texto.configure(text=f"{livro}")       

    def capturar(self,event):
        # Ignora teclas de navegação para permitir apagar e mover o cursor
        if event.keysym in ("BackSpace", "Delete", "Left", "Right"):
            return