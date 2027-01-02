import tkinter as tk
import customtkinter as ctk
from tools.tools import *
from service.empretimo import Emprestimo_Service
from service.avisos import Aviso_Service
from service.tela_inicio import Inicio_Service
from service.configuracao import Configuracao_Service
from view.Menu.tela_inicio import Tela_Inicio_Menu
from view.Menu.acervo import Acervo_View
from view.Menu.configuracao import Configuracao_View
from view.Menu.emprestimo import Emprestimo_View
from controller.menu_controller import Menu_Controller

class MenuPrincipal:
    def __init__(self, janela,banco,cliente,criptografar):
        
        self.frame = ctk.CTkFrame(janela)
        self.control = None
        # Janela Lateral
        
        self.sidebar = MenuAbalateral(self.frame)
        
        # Janela/Conteiner de Conteudo que alterna.
        self.container = tk.Frame(self.frame)
        
        self.sidebar.mostrar()

        self.container.pack(side="right", fill="both", expand=True)
        
        #self.arearolavel = AreaRolavel(self.container)

        
        
       #instancias
        self.banco = banco
        self.cliente = cliente
        self.validacao = Regras_de_Validacao_Dados()
        self.criptografar = criptografar
        emprestimo_service = Emprestimo_Service(self.banco)
        avisos_service = Aviso_Service(self.banco) 
        inicio_service =Inicio_Service(emprestimo_service,avisos_service)
        configuracao_service = Configuracao_Service(self.banco,self.cliente,self.criptografar,self.validacao)
        tela_inicio = Tela_Inicio_Menu(self.container,self.cliente,inicio_service)
        acervo = Acervo_View(self.container)
        configuracao = Configuracao_View(self.container,configuracao_service)
        emprestimo = Emprestimo_View(self.container)
        telas = {
           "inicio" : tela_inicio,
           "acervo" : acervo,
           "configuracoes" : configuracao,
           "emprestimo" : emprestimo
        }   
        self.controller = Menu_Controller(telas,self)
        self.sidebar.controlador = self.controller
        #############################
         
    def mostrar(self):
      # Mostrar Conteudos
      self.frame.pack(fill="both", expand=True)


    def ocultar(self):
       # Ocultar Conteudos
       self.frame.pack_forget()

    def entrar(self):
       self.mostrar()
       self.controller.navegar("inicio")  

    def sair(self):
       self.ocultar()
       self.control.sair_MenuPrincipal()   
       
class MenuAbalateral:
   def __init__(self,janela):
      
      #frame sidebar
      self.frame = ctk.CTkFrame(janela,fg_color="lightblue", width=200)
      self.controlador = None
      self.criar_widgets()

   def criar_widgets(self):
      #criação dos botões que controlam a alternancia entre telas do Menu
      self.botao_inicio = self.criar_ctkbuttons(self.frame,"Inicio",lambda:self.acessar_tela("inicio"))
      self.botao_acervo = self.criar_ctkbuttons(self.frame,"Acervo",lambda:self.acessar_tela("acervo"))
      self.botao_emprestimo = self.criar_ctkbuttons(self.frame,"Emprestimos",lambda:self.acessar_tela("emprestimo"))
      self.botao_configuracoes = self.criar_ctkbuttons(self.frame,"Configurações",lambda:self.acessar_tela("configuracoes"))
      self.botao_sair = self.criar_ctkbuttons(self.frame,"Sair",self.sair)
      self.botao_sair.configure(hover_color="#fca5a5",text_color="#450a0a")

      # aplicação do gerenciador geometrico pack
      self.botao_sair.pack(side="bottom", fill="x", padx=10, pady=(4, 12))
      separador = ctk.CTkFrame(self.frame, height=1, fg_color="#27272a")
      separador.pack(side="bottom", fill="x", padx=10, pady=(0, 8))

      self.botao_inicio.pack(side="top", fill="x", padx=10, pady=3)
      self.botao_acervo.pack(side="top", fill="x", padx=10, pady=3)
      self.botao_emprestimo.pack(side="top", fill="x", padx=10, pady=3)
      self.botao_configuracoes.pack(side="top", fill="x", padx=10, pady=3)
            
   
   def criar_ctkbuttons(self,janela,texto,comando):
      return ctk.CTkButton(
        janela,
        text=texto,
        anchor="w",                 # alinha à esquerda como em sidebars
        fg_color="transparent",     # sem silhueta em repouso
        hover_color="#93c5fd",      # silhueta aparece no hover
        text_color="#1e293b",
        corner_radius=8,
        height=38,
        command=comando,
    )    
   
   def acessar_tela(self,destino):
      #troca de telas
      print("a")
      self.controlador.navegar(destino)

   def sair(self):
      print("b")
      self.controlador.sair_menu() 

   def mostrar(self):
      self.frame.pack(side="left", fill="y")



            