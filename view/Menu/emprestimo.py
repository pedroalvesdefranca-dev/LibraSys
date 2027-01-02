import customtkinter as ctk

class Emprestimo_View:
    def __init__(self,janela,service=None):
        self.frame = ctk.CTkFrame(janela)
        self.criar_widgets()

    def criar_widgets(self):
         self.criar_widget_saudacao()

    def criar_widget_saudacao(self):
            self.frame_saudacao = ctk.CTkFrame(
                self.frame,
                fg_color="#172554",
                corner_radius=12
            )
            self.frame_saudacao.pack(fill="x", padx=20, pady=15)
                  
            titulo = ctk.CTkLabel(
                self.frame_saudacao,
                text="Emprestimo",
                text_color="white",
                font=("Arial", 24, "bold")
            )  
            titulo.pack(anchor="w", padx=20, pady=(20, 5))
    
            subtitulo = ctk.CTkLabel(
                  self.frame_saudacao,
                  text="Visualize e Gerencie seus Emprestimos",
                  text_color="#DBEAFE"
            )      
            subtitulo.pack(anchor="w", padx=20, pady=(0, 20))
    
    def mostrar(self):
        self.frame.pack(fill="both", expand=True)   
    
    def ocultar(self):
        self.frame.pack_forget()             