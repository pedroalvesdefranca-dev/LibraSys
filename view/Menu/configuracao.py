import customtkinter as ctk

class Configuracao_View:
    def __init__(self,janela,cliente = None,service = None):
        self.frame = ctk.CTkFrame(janela)
        self.cliente = cliente
        self.service = service
        self.modo_edicao = False
        self.criar_widgets()

    def criar_widgets(self):
        self.criar_widget_saudacao()
        self.criar_widget_informacoes()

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

            self.carregar_dados_iniciais()


            # Carrega os dados iniciais e bloqueia os campos
            self.carregar_dados_iniciais()

    def carregar_dados_iniciais(self):
        
        self.matricula_entry.insert(0, "202600481")
        self.matricula_entry.configure(
            state="disabled",
            text_color=("gray40", "gray60"),
            fg_color=("gray85", "gray20") # Fundo sutilmente diferente 
        )
        # Simula dados vindos do banco de dados
        dados = {
            self.nome_entry: "João",
            self.sobrenome_entry: "Silva",
            self.email_entry: "joao.silva@email.com",
            self.celular_entry: "(81) 9 9999-9999"
        }
        for campo, valor in dados.items():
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
            self.modo_edicao = False
            for campo in self.campos:
                campo.configure(state="disabled", text_color=("gray40", "gray60"))
            
            self.btn_atualizar.configure(
                text="Atualizar Informações Cadastrais",
                fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"],
                hover_color=ctk.ThemeManager.theme["CTkButton"]["hover_color"]
            )
            print("Dados salvos:", self.nome_entry.get(), self.sobrenome_entry.get())
    
   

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
            atual = entry_atual.get()
            nova = entry_nova.get()
            confirma = entry_confirma.get()

            # Validações com feedback direto na tela
            if not atual or not nova or not confirma:
                lbl_erro.configure(text="⚠ Preencha todos os campos.")
                return
            if len(nova) < 6:
                lbl_erro.configure(text="⚠ A nova senha deve ter no mínimo 6 caracteres.")
                return
            if nova != confirma:
                lbl_erro.configure(text="⚠ A nova senha e a confirmação não coincidem.")
                return

            # Se passou nas validações: salva no banco e fecha
            lbl_erro.configure(text="")
            print("Senha atualizada com sucesso!")
            janela.destroy()

        ctk.CTkButton(
            frame,
            text="Confirmar Nova Senha",
            height=38,
            command=confirmar_troca
        ).pack(fill="x", pady=(4, 0))

    def mostrar(self):
        self.frame.pack(fill="both", expand=True)   

    def ocultar(self):
        self.frame.pack_forget()     