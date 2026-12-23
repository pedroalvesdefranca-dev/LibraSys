import customtkinter as ctk
from datetime import datetime

class Tela_Inicio_Menu:
   def __init__(self,janela,cliente,service):
      self.frame = ctk.CTkFrame(janela)
      self.cliente = cliente
      self.service = service
      self.criar_widgets()

   def criar_widgets(self):

      self.criar_frames_saudacao()
      self.criar_frames_emprestimo()
      self.criar_frame_avisos()
   
   def criar_frames_saudacao(self):
         
         self.frame_saudacao = ctk.CTkFrame(
              self.frame,
              fg_color="#172554",
              corner_radius=12
          )
         self.frame_saudacao.pack(fill="x", padx=20, pady=15)
      
         self.titulo = ctk.CTkLabel(
              self.frame_saudacao,
              text="",
              text_color="white",
              font=("Arial", 24, "bold")
          )
         self.titulo.pack(anchor="w", padx=20, pady=(20, 5))
      
         self.subtitulo = ctk.CTkLabel(
              self.frame_saudacao,
              text="Seja bem-vindo(a) à biblioteca.",
              text_color="#DBEAFE"
          )
         self.subtitulo.pack(anchor="w", padx=20, pady=(0, 20))

   def criar_frames_emprestimo(self):
      
      self.frame_emprestimos = ctk.CTkFrame(
        self.frame,
        fg_color="#172B4D",
        corner_radius=12
    )
      self.frame_emprestimos.pack(
         fill="x",
         padx=20,
         pady=15
      )

      self.titulo_emprestimos = ctk.CTkLabel(
         self.frame_emprestimos,
         text="Situação dos empréstimos",
         font=("Arial", 18, "bold"),
         text_color="#93C5FD"
      )

      self.titulo_emprestimos.pack(
         anchor="w",
         padx=20,
         pady=(15, 5)
      )

      self.mensagem_emprestimos = ctk.CTkLabel(
         self.frame_emprestimos,
         text="Você não possui empréstimos ativos.",
         font=("Arial", 15),
         text_color="#FFFFFF",
         wraplength=500,
         justify="left"
      )

      self.mensagem_emprestimos.pack(
         anchor="w",
         padx=20,
         pady=(5, 15)
      )
      self.label_atrasado = ctk.CTkLabel(
         self.frame_emprestimos,
         text="",
         text_color="#EF4444",
         font=("Arial", 14, "bold")
      )

      self.label_hoje = ctk.CTkLabel(
         self.frame_emprestimos,
         text="",
         text_color="#F97316",
         font=("Arial", 14, "bold")
      )

      self.label_proximo = ctk.CTkLabel(
         self.frame_emprestimos,
         text="",
         text_color="#F59E0B",
         font=("Arial", 14, "bold")
      )

   def criar_frame_avisos(self):

    self.frame_avisos = ctk.CTkFrame(
        self.frame,
        fg_color="transparent"
    )
    self.frame_avisos.pack(fill="x", padx=20, pady=15)

    self.titulo_avisos = ctk.CTkLabel(
        self.frame_avisos,
        text="Avisos da biblioteca",
        font=("Arial", 18, "bold")
    )
    self.titulo_avisos.pack(anchor="w", pady=10)

    self.lista_avisos = ctk.CTkScrollableFrame(
        self.frame_avisos,
        height=200
    )
    self.lista_avisos.pack(fill="x", expand=True)

   def criar_card_aviso(self, titulo, mensagem, data):

    card = ctk.CTkFrame(
        self.lista_avisos,
        fg_color="#172B4D",
        corner_radius=10
    )
    card.pack(fill="x", padx=5, pady=5)

    ctk.CTkLabel(
        card,
        text=titulo,
        font=("Arial", 16, "bold"),
        text_color="#93C5FD"
    ).pack(anchor="w", padx=15, pady=(10, 3))

    ctk.CTkLabel(
        card,
        text=mensagem,
        font=("Arial", 14),
        text_color="#FFFFFF",
        wraplength=500,
        justify="left"
    ).pack(anchor="w", padx=15, pady=3)

    ctk.CTkLabel(
        card,
        text=data,
        font=("Arial", 11),
        text_color="#B0BEC5"
    ).pack(anchor="e", padx=15, pady=(3, 10)) 

   def saudacao_mensagem(self):
      hora = datetime.now().hour
      if 5 <= hora < 12:
         saudacao = "Bom dia"
      elif 12 <= hora < 18:
         saudacao = "Boa tarde"
      else:
         saudacao = "Boa noite"
      
      return saudacao
   
   def atualizar_widgets(self):
      dados = self.service.buscar_dados_inicio(self.cliente.id)
      self.atualizar_saudacao()
      self.atualizar_emprestimos(dados["emprestimos"])
      self.atualizar_avisos(dados["avisos"])

   def atualizar_saudacao(self):
      nome = self.cliente.nome.title()
      sobrenome = self.cliente.sobrenome.title()
      self.titulo.configure(text = f"{self.saudacao_mensagem()}, {nome} {sobrenome}")
   
   def atualizar_emprestimos(self, dados):

    # Esconde as mensagens anteriores
    self.label_atrasado.pack_forget()
    self.label_hoje.pack_forget()
    self.label_proximo.pack_forget()

    if dados["quantidade"]==0 :
        return
    else:
       self.mensagem_emprestimos.configure(text=f"Você possui {dados['quantidade']} Empréstimos ativo(s)")  
    if dados["atrasado"] > 0:
        self.label_atrasado.configure(
            text=f"Você possui {dados['atrasado']} empréstimo(s) atrasado(s)."
        )
        self.label_atrasado.pack(anchor="w", padx=15, pady=3)

    if dados["hoje"] > 0:
        self.label_hoje.configure(
            text=f"Você possui {dados['hoje']} devolução(ões) prevista(s) para hoje."
        )
        self.label_hoje.pack(anchor="w", padx=15, pady=3)

    if dados["proximo"] > 0:
        self.label_proximo.configure(
            text=f"Você possui {dados['proximo']} devolução(ões) nos próximos 3 dias."
        )
        self.label_proximo.pack(anchor="w", padx=15, pady=3)

   def atualizar_avisos(self, avisos):

    for widget in self.lista_avisos.winfo_children():
        widget.destroy()

    if not avisos:
        ctk.CTkLabel(
            self.lista_avisos,
            text="Não existem avisos no momento."
        ).pack(pady=20)
        return

    for titulo, mensagem, data in avisos:
        self.criar_card_aviso(titulo, mensagem, data)
   
   def mostrar(self):
      self.atualizar_widgets()
      self.frame.pack(fill="both", expand=True)
   
   def ocultar(self):
      self.frame.pack_forget()    
