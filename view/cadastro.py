import tkinter as tk
import customtkinter as ctk

class Formulario_cadastro:
    
    def __init__(self,service,janela):
        self.service = service
        self.controlador= None
        self.frame=ctk.CTkFrame(janela)      
        self.NUM_LINHAS=18
        self.NUM_COLUNAS=9
        self.criar_widgets()
    
    def mostrar(self):
        self.frame.pack(fill="both", expand=True)

    def ocultar(self):
        self.frame.pack_forget()

    def criar_widgets(self):
            
            bloco_inferior=ctk.CTkFrame(self.frame)

            for i in range(self.NUM_LINHAS):
                self.frame.rowconfigure(i, weight=1)
            
            for j in range(self.NUM_COLUNAS):
                self.frame.columnconfigure(j, weight=1)

            titulo=ctk.CTkLabel(self.frame,text="Preencha Todos os campos a seguir")
    
            m_nome=ctk.CTkLabel(self.frame,text="Nome")
            self.nome=ctk.CTkEntry(self.frame,placeholder_text="Digite seu Nome")
    
            m_sobrenome=ctk.CTkLabel(self.frame,text="Sobrenome")
            self.sobrenome=ctk.CTkEntry(self.frame,placeholder_text="Digite seu Sobrenome Completo")
    
            m_senha=ctk.CTkLabel(self.frame,text="Crie sua senha (Mínimo de 5 caracteres)")
            self.senha=ctk.CTkEntry(self.frame,placeholder_text="Digite a Senha (Mínimo 5 caracteres)")
            
            m_confirmar_senha=ctk.CTkLabel(self.frame,text="Confirme Sua Senha")
            self.confirmar_senha=ctk.CTkEntry(self.frame,placeholder_text="Repita a Senha Criada")

            m_celular=ctk.CTkLabel(self.frame,text="Celular (somente números deve conter o DDD)")
            self.celular=ctk.CTkEntry(self.frame,placeholder_text="(11) 9 1111-1111")
            self.celular.bind("<KeyRelease>", self.formatar_telefone)
    
            m_email=ctk.CTkLabel(self.frame,text="email")
            self.email=ctk.CTkEntry(self.frame,placeholder_text="Digite um email Valido")
            
    
            botao_de_finalizacao_cadastro=ctk.CTkButton(self.frame,text="Finalizar",width=11,height=2,command=lambda:self.Enviar_e_Validar_dados() )
            self.error_label=ctk.CTkLabel(self.frame, text="", text_color="white")

            titulo.grid(row=0,column=1,columnspan=7,pady=20)

            m_nome.grid(row=2,column=1,columnspan=7,padx=10,pady=10)

            self.nome.grid(row=3,column=1,columnspan=7,padx=5,pady=5)

            m_sobrenome.grid(row=4,column=1,columnspan=7,padx=10,pady=10)

            self.sobrenome.grid(row=5,column=1,columnspan=7,padx=5,pady=5)

            m_celular.grid(row=10,column=1,columnspan=7,padx=10,pady=10)
            
            self.celular.grid(row=11,column=1,columnspan=7,padx=5,pady=5)
            
            m_email.grid(row=12,column=1,columnspan=7,padx=10,pady=10)
            
            self.email.grid(row=13,column=1,columnspan=7,padx=5,pady=5)

            m_senha.grid(row=6,column=1,columnspan=7,padx=10,pady=10)

            self.senha.grid(row=7,column=1,columnspan=7,padx=5,pady=5)

            m_confirmar_senha.grid(row=8,column=1,columnspan=7,padx=10,pady=10)

            self.confirmar_senha.grid(row=9,column=1,columnspan=7,padx=5,pady=5)

            

            botao_de_finalizacao_cadastro.grid(row=14,column=1,columnspan=7,padx=10,pady=10)

            self.error_label.grid(row=15,column=1,columnspan=7,padx=15,pady=15)

            self.frame.rowconfigure(16, weight=3)


            bloco_inferior.grid(row=17,column=0,columnspan=9,sticky="se",padx=15,pady=15)
            ctk.CTkButton(bloco_inferior,text="Voltar",width=6,height=2,command=lambda:self.retornar_tela_inicial()).pack()

    def formatar_telefone(self,event):
        # Ignora teclas de navegação para permitir apagar e mover o cursor
        if event.keysym in ("BackSpace", "Delete", "Left", "Right"):
            return

        # 1. Pega apenas os dígitos e limita a 11 números (DDD + 9 dígitos)
        apenas_numeros = "".join(filter(str.isdigit, self.celular.get()))[:11]

        # 2. Monta a máscara progressivamente conforme a quantidade de dígitos
        formatado = ""
        if len(apenas_numeros) > 0:
            formatado += f"({apenas_numeros[:2]}"
        if len(apenas_numeros) >= 2:
            formatado += ") "
        if len(apenas_numeros) > 2:
            formatado += f"{apenas_numeros[2:3]}"
        if len(apenas_numeros) > 3:
            formatado += f" {apenas_numeros[3:7]}"
        if len(apenas_numeros) > 7:
            formatado += f"-{apenas_numeros[7:11]}"

        # 3. Atualiza o campo e joga o cursor para o final
        self.celular.delete(0, "end")
        self.celular.insert(0, formatado)
        

    def Enviar_e_Validar_dados(self):
        
        dados = {
            "nome":self.nome.get(),
            "sobrenome":self.sobrenome.get(),
            "celular" : self.celular.get(),
            "email": self.email.get(),
            "senha": self.senha.get(),
            "confirmacao_senha":self.confirmar_senha.get()
        }
        
        situacao,codigo = self.service.validar(dados)

        if situacao=="error":

            if codigo == 1:
                self.error_label.configure(text="Nome Invalido",corner_radius=8, border_width=2,fg_color="red")
                self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent")) 

            elif codigo == 2:
                 self.error_label.configure(text="Sobrenome Invalido",corner_radius=8, border_width=2,fg_color="red")
                 self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent"))  

            elif codigo == 3:
                self.error_label.configure(text="Celular Invalido",corner_radius=8, border_width=2,fg_color="red")
                self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent"))

            elif codigo == 4:
                self.error_label.configure(text="Email Invalido",corner_radius=8, border_width=2,fg_color="red")
                self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent")) 

            elif codigo == 5:
                self.error_label.configure(text="Senha Invalida",corner_radius=8, border_width=2,fg_color="red")
                self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent"))  

            elif codigo == 6:
                self.error_label.configure(text="Confirmação de senha Incorreta",corner_radius=8, border_width=2,fg_color="red")
                self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent")) 

            elif codigo == 7:
                self.error_label.configure(text="Erro Inesperado , 7",corner_radius=8, border_width=2,fg_color="red")  
                self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent"))

            elif codigo == 8:
                self.error_label.configure(text="Erro Inesperado , 8",corner_radius=8, border_width=2,fg_color="red")  
                self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent")) 
            elif codigo == 9:
                self.error_label.configure(text="Erro Inesperado , 9",corner_radius=8, border_width=2,fg_color="red")  
                self.frame.after(3000,lambda:self.error_label.configure(text="",corner_radius=0, border_width=0, fg_color="transparent"))                       

        elif situacao=="pass":
            self.ir_para_finalizacao()

        
    def ir_para_finalizacao(self):
       self.limpar_inputs()
       self.controlador.navegar("Finalizacao_cadastro")
       
    def retornar_tela_inicial(self):
        self.limpar_inputs()
        self.controlador.navegar("Login")

    def limpar_inputs(self):
        self.nome.delete(0,"end")
        self.sobrenome.delete(0,"end")
        self.celular.delete(0,"end")
        self.email.delete(0,"end")
        self.senha.delete(0,"end")
        self.confirmar_senha.delete(0,"end")


class Finalizacao_cadastro:
        def __init__(self,service,janela):
            self.frame = ctk.CTkFrame(janela)
            self.service = service
            self.controlador = None
            self.NUM_LINHAS=10
            self.NUM_COLUNAS=9
            self.criar_widgets()

        def mostrar(self):
            self.texto3.configure(text=f"{self.service.id}")
            self.frame.pack(fill="both", expand=True)
        
        def ocultar(self):
            self.frame.pack_forget()

        def criar_widgets(self):
            for i in range(self.NUM_LINHAS):
                    self.frame.rowconfigure(i, weight=1)
                                
            for j in range(self.NUM_COLUNAS):
                self.frame.columnconfigure(j, weight=1)
            
            texto1 = ctk.CTkLabel(self.frame,text="CADASTRO REALIZADO COM SUCESSO")
            texto2 = ctk.CTkLabel(self.frame,text="SEU NUMERO DE MATRICULA É:")
            self.texto3 = ctk.CTkLabel(self.frame,text=f"( {self.service.id} )",text_color="green")
            
            texto1.grid(row=5,column=1,columnspan=7,padx=5,pady=5)
            texto2.grid(row=6,column=1,columnspan=7,padx=5,pady=5)
            self.texto3.grid(row=7,column=1,columnspan=7,padx=5,pady=5)
            ctk.CTkButton(self.frame,text="retornar ao login",command = lambda : self.retornar_tela_inicial()).grid(row=8,column=1,columnspan=7,padx=5,pady=5)

        def retornar_tela_inicial(self):
            self.controlador.navegar("Login")     

                
            