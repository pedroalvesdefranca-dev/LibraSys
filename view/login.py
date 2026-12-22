import tkinter as tk
import customtkinter as ctk

class Login_view:
    def __init__(self,service,janela):
        
        self.service = service
        self.controlador= None
        self.frame=ctk.CTkFrame(janela)
        self.NUM_LINHAS=16
        self.NUM_COLUNAS=9
        self.criar_widgets()

    def mostrar(self):
        self.frame.pack(fill="both", expand=True)
    
    def ocultar(self):
        self.frame.pack_forget()

    def criar_widgets(self):
        
        
        bloco_inferior=ctk.CTkFrame(self.frame)
        
        for i in range(self.NUM_LINHAS):
            self.frame.rowconfigure(i,weight=1)

        for j in range(self.NUM_COLUNAS):
            self.frame.columnconfigure(j, weight=1)

        self.frame.rowconfigure(8, weight=3) 
        self.error_label=ctk.CTkLabel(self.frame, text="", text_color="white")
        self.error_label.grid(row=9, column=1, columnspan=7)

        ctk.CTkLabel(self.frame,text="Bem-Vindo(a)",font=("Arial", 16, "bold")).grid(row=0,column=1,columnspan=7,pady=20)

        id_main_text=ctk.CTkLabel(self.frame,text="ID")
        self.id_input=ctk.CTkEntry(self.frame)

        senha_main_text=ctk.CTkLabel(self.frame,text="SENHA")
        self.senha_input=ctk.CTkEntry(self.frame,show="*")
        
        self.mostrar_senha = ctk.BooleanVar()
        
        caixa_de_selecao= ctk.CTkCheckBox(
            self.frame,
            text="Mostrar senha",
            command=lambda:self.alterar_senha(self.senha_input,self.mostrar_senha),
            variable=self.mostrar_senha
        )
        
        id_main_text.grid(row=2,column=1,columnspan=7,padx=10, pady=5)
        self.id_input.grid(row=3,column=1,columnspan=7,padx=10, pady=5)
        senha_main_text.grid(row=4,column=1,columnspan=7,padx=10, pady=5)
        self.senha_input.grid(row=5,column=1,columnspan=7,padx=10, pady=5)
        caixa_de_selecao.grid(row=6,column=1,columnspan=7,padx=3, pady=3)

        

        botao_main_acesso=ctk.CTkButton(self.frame, text="acessar",width=10,height=2,command=lambda:self.verificar_dados())
        botao_main_acesso.grid(row=8,column=1,columnspan=7)

        bloco_inferior.grid(row=15,column=0,columnspan=9,sticky="se",padx=15,pady=15)
        mensagem_cadastro1=ctk.CTkLabel(bloco_inferior,text="Não possui Cadastro?")
        mensagem_cadastro2=ctk.CTkLabel(bloco_inferior,text="Realize o cadastro da nossa biblioteca")
        botao_cadastro=ctk.CTkButton(bloco_inferior, text="Cadastrar-se",width=11,height=2,command=lambda:self.acessar_cadastro())
        
        mensagem_cadastro1.pack()
        mensagem_cadastro2.pack()
        botao_cadastro.pack(pady=5)
    
    def alterar_senha(self,entrada,mostrar):
        entrada.configure(show="" if mostrar.get() else "*")

    def verificar_dados(self):
        
        dados = { 
            "matricula" : self.id_input.get(),
            "senha" : self.senha_input.get()
        }

        situacao,codigo = self.service.verificar(dados)  

        if situacao=="error":
            if codigo==1:
                self.error_label.configure(text="Id/Senha incorreto",corner_radius=8, border_width=2,fg_color="red")
                self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent"))
            elif codigo==2:
                self.error_label.configure(text="Erro Inesperado tente novamente",corner_radius=8, border_width=2,fg_color="red")
                self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent"))  
        
        elif situacao=="pass" and codigo==0:
            self.acessar_menu()
        else:
            self.error_label.configure(text="Erro Inesperado tente novamente,33",corner_radius=8, border_width=2,fg_color="red")           
            self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent"))

    def acessar_menu(self):
        self.limpar_inputs()
        self.controlador.navegar_MenuPrincipal()      

    def acessar_cadastro(self):
        self.limpar_inputs()
        self.controlador.navegar("Formulario_cadastro")

    def limpar_inputs(self):
        self.senha_input.delete(0,"end")
        self.id_input.delete(0,"end")            

