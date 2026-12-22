import customtkinter as ctk

class Tela_Inicio_Menu:
   def __init__(self,janela,cliente):
      self.frame = ctk.CTkFrame(janela)
      self.cliente = cliente
      self.criar_widgets()

   def criar_widgets(self):
      self.titulo = ctk.CTkLabel(self.frame,text="Olá")
      self.titulo.pack(fill="both", expand=True)
   
   def mostrar(self):
      nome_formatado = self.cliente.nome.title()
      sobrenome_formatado = self.cliente.sobrenome.title()
      self.titulo.configure(text=f"Olá {nome_formatado}, {sobrenome_formatado}")
      self.frame.pack()
   
   def ocultar(self):
      self.frame.pack_forget()    
