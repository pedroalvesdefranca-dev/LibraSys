import customtkinter as ctk

class Configuracao_View:
    def __init__(self,janela,service):
        self.frame = ctk.CTkFrame(janela)
        self.service = service
        self.modo_edicao = False
        self.criar_widgets()

    def criar_widgets(self):
        self.criar_widget_saudacao()
        self.criar_widget_informacoes()
        self.criar_widget_sistema()

    def criar_widget_saudacao(self):
        self.frame_saudacao = ctk.CTkFrame(
            self.frame,
            fg_color="#172554",
            corner_radius=12
        )
        self.frame_saudacao.pack(fill="x", padx=20, pady=15)
              
        titulo = ctk.CTkLabel(
            self.frame_saudacao,
            text="Configurações",
            text_color="white",
            font=("Arial", 24, "bold")
        )  
        titulo.pack(anchor="w", padx=20, pady=(20, 5))

        subtitulo = ctk.CTkLabel(
              self.frame_saudacao,
              text="Atualize Dados Cadastrais",
              text_color="#DBEAFE"
        )      
        subtitulo.pack(anchor="w", padx=20, pady=(0, 20))

    def criar_widget_informacoes(self):

            self.frame_informacoes = ctk.CTkFrame(self.frame, fg_color="transparent")
            self.frame_informacoes.pack(fill="both", expand=True, padx=20, pady=15)

            self.frame_informacoes.grid_columnconfigure(0, weight=1, uniform="grupo")
            self.frame_informacoes.grid_columnconfigure(1, weight=1, uniform="grupo")

            # Título
            ctk.CTkLabel(
                self.frame_informacoes,
                text="Dados Cadastrais",
                font=ctk.CTkFont(size=20, weight="bold"),
                text_color="#93C5FD"
            ).grid(row=0, column=0, columnspan=2, sticky="w", padx=10, pady=(0, 15))

            # --- LINHA 1: Matrícula (Apenas leitura, nunca entra em self.campos) ---
            ctk.CTkLabel(self.frame_informacoes, text="Matrícula (Somente leitura)").grid(
                row=1, column=0, sticky="w", padx=10
            )
            self.matricula_entry = ctk.CTkEntry(
                self.frame_informacoes, height=38, corner_radius=8
            )
            self.matricula_entry.grid(row=2, column=0, sticky="ew", padx=10, pady=(0, 15))

            # --- LINHA 2: Nome e Sobrenome ---
            ctk.CTkLabel(self.frame_informacoes, text="Nome").grid(row=3, column=0, sticky="w", padx=10)
            self.nome_entry = ctk.CTkEntry(self.frame_informacoes, height=38, corner_radius=8)
            self.nome_entry.grid(row=4, column=0, sticky="ew", padx=10, pady=(0, 15))

            ctk.CTkLabel(self.frame_informacoes, text="Sobrenome").grid(row=3, column=1, sticky="w", padx=10)
            self.sobrenome_entry = ctk.CTkEntry(self.frame_informacoes, height=38, corner_radius=8)
            self.sobrenome_entry.grid(row=4, column=1, sticky="ew", padx=10, pady=(0, 15))

            # --- LINHA 3: E-mail e Celular ---
            ctk.CTkLabel(self.frame_informacoes, text="E-mail").grid(row=5, column=0, sticky="w", padx=10)
            self.email_entry = ctk.CTkEntry(self.frame_informacoes, height=38, corner_radius=8)
            self.email_entry.grid(row=6, column=0, sticky="ew", padx=10, pady=(0, 20))

            ctk.CTkLabel(self.frame_informacoes, text="Celular").grid(row=5, column=1, sticky="w", padx=10)
            self.celular_entry = ctk.CTkEntry(self.frame_informacoes, height=38, corner_radius=8)
            self.celular_entry.bind("<KeyRelease>", self.formatar_telefone)
            self.celular_entry.grid(row=6, column=1, sticky="ew", padx=10, pady=(0, 20))

            # Apenas os campos editáveis entram nesta lista
            self.campos = [
                self.nome_entry,
                self.sobrenome_entry,
                self.email_entry,
                self.celular_entry
            ]

            self.btn_senha = ctk.CTkButton(
                self.frame_informacoes,
                text="Alterar Senha",
                height=38,
                fg_color="transparent",
                border_width=1,
                border_color=("gray60", "gray40"),
                text_color=("gray20", "gray90"),
                hover_color=("gray85", "gray25"),
                command=self.abrir_janela_senha
            )
            self.btn_senha.grid(row=7, column=0, sticky="w", padx=10)

            self.btn_atualizar = ctk.CTkButton(
                self.frame_informacoes,
                text="Atualizar Informações Cadastrais",
                height=38,
                command=self.alternar_edicao
            )
            self.btn_atualizar.grid(row=7, column=1, sticky="e", padx=10)

            self.mensagem_sinalizacao = ctk.CTkLabel(self.frame_informacoes, text="")
            self.mensagem_sinalizacao.grid(row=8, column=0, columnspan=3, padx=10, pady=10)
    
    def criar_widget_sistema(self):
        
        ctk.CTkLabel(
            self.frame_informacoes,
            text="Sistema",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=("#2563EB", "#93C5FD") # Tupla: azul escuro no claro, azul claro no escuro
        ).grid(row=10, column=0, columnspan=2, sticky="w", padx=15, pady=(20, 10))

        # 3. Rótulo descritivo na esquerda (row 11, column 0)
        ctk.CTkLabel(
            self.frame_informacoes,
            text="Tema da interface:",
            font=ctk.CTkFont(size=14)
        ).grid(row=11, column=0, sticky="w", padx=15, pady=10)

        # 4. Seletor alinhado na mesma linha, à direita ou logo ao lado (row 11, column 1)
        def mudar_tema(novo_tema):
            mapa_temas = {"Sistema": "system", "Escuro": "dark", "Claro": "light"}
            ctk.set_appearance_mode(mapa_temas[novo_tema])

        seletor = ctk.CTkOptionMenu(
            self.frame_informacoes,
            values=["Sistema", "Escuro", "Claro"],
            width=140,
            command=mudar_tema
        )
        seletor.grid(row=11, column=1, sticky="e", padx=15, pady=10)
            
        
    def formatar_telefone(self,event):
            # Ignora teclas de navegação para permitir apagar e mover o cursor
            if event.keysym in ("BackSpace", "Delete", "Left", "Right"):
                return
    
            # 1. Pega apenas os dígitos e limita a 11 números (DDD + 9 dígitos)
            apenas_numeros = "".join(filter(str.isdigit, self.celular_entry.get()))[:11]
    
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
            self.celular_entry.delete(0, "end")
            self.celular_entry.insert(0, formatado)
                   
    def carregar_dados_iniciais(self):
        
        dados = self.service.consultar_dados_salvos()

        self.matricula_entry.insert(0,dados["id"])
        self.matricula_entry.configure(
            state="disabled",
            text_color=("gray40", "gray60"),
            fg_color=("gray85", "gray20") # Fundo sutilmente diferente 
        )
    
        dados = {
            self.nome_entry: dados["nome"].title(),
            self.sobrenome_entry: dados["sobrenome"].title(),
            self.email_entry: dados["email"],
            self.celular_entry: dados["celular"]
        }
        for campo, valor in dados.items():
            campo.delete(0,"end")
            campo.insert(0, valor)
            # Bloqueia o campo após inserir o texto inicial
            campo.configure(state="disabled", text_color=("gray40", "gray60"))

    def alternar_edicao(self):

        if not self.modo_edicao:
            # --- LIBERA PARA EDIÇÃO ---
            self.modo_edicao = True
            for campo in self.campos:
                campo.configure(state="normal", text_color=("black", "white"))
            
            self.nome_entry.focus() # Coloca o cursor piscando no primeiro campo
            self.btn_atualizar.configure(text="Salvar Alterações", fg_color="#16A34A", hover_color="#15803D")
        else:
            # --- SALVA E BLOQUEIA NOVAMENTE ---
            
            dados_digitados = {
                "nome" : self.nome_entry.get(),
                "sobrenome" : self.sobrenome_entry.get(),
                "celular" : self.celular_entry.get(),
                "email" : self.email_entry.get()
            }
            resultado_edicao = self.service.analisar_dados(dados_digitados)

            if resultado_edicao["sucesso"]:
                self.modo_edicao = False
                self.carregar_dados_iniciais()
                for campo in self.campos:
                    campo.configure(state="disabled", text_color=("gray40", "gray60"))
                
                self.btn_atualizar.configure(
                    text="Atualizar Informações Cadastrais",
                    fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"],
                    hover_color=ctk.ThemeManager.theme["CTkButton"]["hover_color"]
                )
                self.mensagem_sinalizacao.configure(text=f"{resultado_edicao["mensagem"]}",text_color="green")
                self.frame_informacoes.after(3000,lambda:self.mensagem_sinalizacao.configure(text=""))
            
            else:
                self.mensagem_sinalizacao.configure(text=f"{resultado_edicao["mensagem"]}",text_color="red")
                self.frame_informacoes.after(3000,lambda:self.mensagem_sinalizacao.configure(text=""))
   

    def abrir_janela_senha(self):
        janela = ctk.CTkToplevel(self.frame)
        janela.title("Alterar Senha")
        janela.geometry("380x410")
        janela.resizable(False, False)

        janela.transient(self.frame)
        janela.grab_set()
        janela.after(100, janela.focus_force)

        frame = ctk.CTkFrame(janela, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=25, pady=20)

        # Função auxiliar para criar campo de senha com botão de olho ao lado
        def criar_campo_senha(texto_label):
            ctk.CTkLabel(frame, text=texto_label, font=ctk.CTkFont(weight="bold")).pack(anchor="w", pady=(0, 4))
            
            container = ctk.CTkFrame(frame, fg_color="transparent")
            container.pack(fill="x", pady=(0, 12))

            entry = ctk.CTkEntry(container, show="•", height=36)
            entry.pack(side="left", fill="x", expand=True, padx=(0, 6))

            def alternar_visibilidade():
                if entry.cget("show") == "•":
                    entry.configure(show="")
                    btn_olho.configure(text="🙈") # Ocultar
                else:
                    entry.configure(show="•")
                    btn_olho.configure(text="👁")  # Mostrar

            btn_olho = ctk.CTkButton(
                container,
                text="👁",
                width=36,
                height=36,
                fg_color=("gray80", "gray25"),
                hover_color=("gray70", "gray35"),
                text_color=("black", "white"),
                command=alternar_visibilidade
            )
            btn_olho.pack(side="right")
            return entry

        # Cria os 3 campos já com ícone de olho
        entry_atual = criar_campo_senha("Senha Atual")
        entry_nova = criar_campo_senha("Nova Senha")
        entry_confirma = criar_campo_senha("Confirmar Nova Senha")

        # Label de erro inline (começa vazio e discreto)
        lbl_erro = ctk.CTkLabel(
            frame,
            text="",
            text_color="#EF4444", 
            font=ctk.CTkFont(size=12, weight="bold")
        )
        lbl_erro.pack(anchor="w", pady=(0, 8))

        def confirmar_troca():
            dados_digitados = {
                "senha_atual" : entry_atual.get(),
                "senha_nova" : entry_nova.get(),
                "confirmacao_senha" : entry_confirma.get()
            }

            #Validacao por service
            resultado_edicao = self.service.atualizar_senha(dados_digitados)

            if resultado_edicao["sucesso"]:
                self.mensagem_sinalizacao.configure(text=f"{resultado_edicao['mensagem']}",text_color="green")
                self.frame.after(3000,lambda:self.mensagem_sinalizacao.configure(text=""))
                janela.destroy()
            
            else:
                lbl_erro.configure(text=f"⚠️ {resultado_edicao['mensagem']}")
                frame.after(3000,lambda:lbl_erro.configure(text=""))
            
        ctk.CTkButton(
            frame,
            text="Confirmar Nova Senha",
            height=38,
            command=confirmar_troca
        ).pack(fill="x", pady=(4, 0))

    def mostrar(self):
        self.carregar_dados_iniciais()
        self.frame.pack(fill="both", expand=True)   

    def ocultar(self):
        self.frame.pack_forget()     