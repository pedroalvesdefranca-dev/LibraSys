import tkinter as tk
from tools.tools import AreaRolavel

class MenuPrincipal:
    def __init__(self, janela):

        # Frame Principla
        self.frame = tk.Frame(janela)
        
        # Janela Lateral
        self.sidebar = tk.Frame(self.frame, bg="lightblue", width=200)
        
        # Janela/Conteiner de Conteudo que alterna.
        self.container = tk.Frame(self.frame)
        
        self.sidebar.pack(side="left", fill="y")
        self.container.pack(side="right", fill="both", expand=True)
        
        self.arearolavel = AreaRolavel(self.container)
           
    def mostrar(self):
      # Mostrar Conteudos
      self.frame.pack(fill="both", expand=True)


    def ocultar(self):
       # Ocultar Conteudos
       self.frame.pack_forget()
       
class MenuAbalateral:
   def __init__(self):
      pass
   
   def criar_widgets(self):
      pass      
       
class Tela_Inicio_Menu:
   def __init__(self,janela):
      self.frame = tk.Frame(janela)
      self.criar_widgets()

   def criar_widgets(self):
      titulo = tk.Label(self.frame,text="EAE")
      titulo.pack()
   
   def mostrar(self):
      self.frame.grid()
   
   def ocultar(self):
      self.frame.grid_remove()    

            