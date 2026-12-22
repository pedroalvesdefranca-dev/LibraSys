import tkinter as tk


class Formulario_cadastro:
    
    def __init__(self,service,janela):
        self.service = service
        self.controlador= None
        self.frame=tk.Frame(janela)      
        self.NUM_LINHAS=18
        self.NUM_COLUNAS=9
        self.criar_widgets()
    
    def mostrar(self):
        self.frame.pack(fill="both", expand=True)

    def ocultar(self):
        self.frame.pack_forget()

    def criar_widgets(self):
            
            bloco_inferior=tk.Frame(self.frame)

            for i in range(self.NUM_LINHAS):
                self.frame.rowconfigure(i, weight=1)
            
            for j in range(self.NUM_COLUNAS):
                self.frame.columnconfigure(j, weight=1)

            titulo=tk.Label(self.frame,text="Preencha Todos os campos a seguir")
    
            m_nome=tk.Label(self.frame,text="Nome")
            self.nome=tk.Entry(self.frame)
    
            m_sobrenome=tk.Label(self.frame,text="Sobrenome")
            self.sobrenome=tk.Entry(self.frame)
    
            m_senha=tk.Label(self.frame,text="Crie sua senha (Mínimo de 5 caracteres)")
            self.senha=tk.Entry(self.frame)
            
            m_confirmar_senha=tk.Label(self.frame,text="Confirme Sua Senha")
            self.confirmar_senha=tk.Entry(self.frame)

            m_celular=tk.Label(self.frame,text="Celular (somente números deve conter o DDD)")
            self.celular=tk.Entry(self.frame)
            
    
            m_email=tk.Label(self.frame,text="email")
            self.email=tk.Entry(self.frame)
            
    
            botao_de_finalizacao_cadastro=tk.Button(self.frame,text="Finalizar",width=11,height=2,command=lambda:self.Enviar_e_Validar_dados() )
            self.error_label=tk.Label(self.frame, text="", fg="red")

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
            tk.Button(bloco_inferior,text="Voltar",width=6,height=2,command=lambda:self.retornar_tela_inicial()).pack()

    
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
                self.error_label.config(text="Nome Invalido")
                self.frame.after(3000,lambda:self.error_label.config(text="")) 

            elif codigo == 2:
                 self.error_label.config(text="Nome Invalido")
                 self.frame.after(3000,lambda:self.error_label.config(text=""))  

            elif codigo == 3:
                self.error_label.config(text="Celular Invalido")
                self.frame.after(3000,lambda:self.error_label.config(text=""))

            elif codigo == 4:
                self.error_label.config(text="Email Invalido")
                self.frame.after(3000,lambda:self.error_label.config(text="")) 

            elif codigo == 5:
                self.error_label.config(text="Senha Invalida")
                self.frame.after(3000,lambda:self.error_label.config(text=""))  

            elif codigo == 6:
                self.error_label.config(text="Confirmação de senha Incorreta")
                self.frame.after(3000,lambda:self.error_label.config(text="")) 

            elif codigo == 7:
                self.error_label.config(text="Erro Inesperado , 7")  
                self.frame.after(3000,lambda:self.error_label.config(text=""))

            elif codigo == 8:
                self.error_label.config(text="Erro Inesperado , 8")  
                self.frame.after(3000,lambda:self.error_label.config(text="")) 
            elif codigo == 9:
                self.error_label.config(text="Erro Inesperado , 9")  
                self.frame.after(3000,lambda:self.error_label.config(text=""))                       

        elif situacao=="pass":
            self.ir_para_finalizacao()

        
    def ir_para_finalizacao(self):
       self.limpar_inputs()
       self.controlador.navegar("Finalizacao_cadastro")
       
    def retornar_tela_inicial(self):
        self.limpar_inputs()
        self.controlador.navegar("Login")

    def limpar_inputs(self):
        self.nome.delete(0,tk.END)
        self.sobrenome.delete(0,tk.END)
        self.celular.delete(0,tk.END)
        self.email.delete(0,tk.END)
        self.senha.delete(0,tk.END)
        self.confirmar_senha.delete(0,tk.END)


class Finalizacao_cadastro:
        def __init__(self,service,janela):
            self.frame = tk.Frame(janela)
            self.service = service
            self.controlador = None
            self.NUM_LINHAS=10
            self.NUM_COLUNAS=9
            self.criar_widgets()

        def mostrar(self):
            self.texto3.config(text=f"{self.service.id}")
            self.frame.pack(fill="both", expand=True)
        
        def ocultar(self):
            self.frame.pack_forget()

        def criar_widgets(self):
            for i in range(self.NUM_LINHAS):
                    self.frame.rowconfigure(i, weight=1)
                                
            for j in range(self.NUM_COLUNAS):
                self.frame.columnconfigure(j, weight=1)
            
            texto1 = tk.Label(self.frame,text="CADASTRO REALIZADO COM SUCESSO")
            texto2 = tk.Label(self.frame,text="SEU NUMERO DE MATRICULA É:")
            self.texto3 = tk.Label(self.frame,text=f"( {self.service.id} )",fg="green")
            
            texto1.grid(row=5,column=1,columnspan=7,padx=5,pady=5)
            texto2.grid(row=6,column=1,columnspan=7,padx=5,pady=5)
            self.texto3.grid(row=7,column=1,columnspan=7,padx=5,pady=5)
            tk.Button(self.frame,text="retornar ao login",command = lambda : self.retornar_tela_inicial()).grid(row=8,column=1,columnspan=7,padx=5,pady=5)

        def retornar_tela_inicial(self):
            self.controlador.navegar("Login")     

                
            