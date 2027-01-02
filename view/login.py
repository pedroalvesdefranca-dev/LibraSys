import tkinter as tk
import customtkinter as ctk
from view.paleta_cores import PALETA_BIBLIOTECA
class Login_view:
    def __init__(self,service,janela):
        
        self.service = service
        self.controlador= None
        self.frame=ctk.CTkFrame(janela)
        self.NUM_LINHAS=16
        self.NUM_COLUNAS=9
        self.criar_widgets()

    def mostrar(self):
        self.atualizar_tema()
        self.frame.pack(fill="both", expand=True)
    
    def ocultar(self):
        self.frame.pack_forget()

    def criar_widgets(self):
        
        self._paleta_login = PALETA_BIBLIOTECA
        self.frame.configure(fg_color=PALETA_BIBLIOTECA["bg_frame"])

        for i in range(self.NUM_LINHAS):
            self.frame.rowconfigure(i, weight=1)
        for j in range(self.NUM_COLUNAS):
            self.frame.columnconfigure(j, weight=1)

        # Faixa central que ocupa a largura disponível com margem lateral
        faixa_central = ctk.CTkFrame(self.frame, fg_color="transparent")
        faixa_central.grid(
            row=0,
            column=0,
            rowspan=self.NUM_LINHAS,
            columnspan=self.NUM_COLUNAS,
            sticky="ew",
            padx=20,
            pady=24,
        )
        faixa_central.columnconfigure(0, weight=1)
        faixa_central.columnconfigure(1, weight=0, minsize=420)
        faixa_central.columnconfigure(2, weight=1)

        # Conteiner central com largura garantida (420px no desktop, adaptável)
        container_central = ctk.CTkFrame(faixa_central, fg_color="transparent")
        container_central.grid(row=0, column=1, sticky="ew")
        container_central.columnconfigure(0, weight=1)

        # Seletor discreto de tema (Claro / Escuro) acima do card
        modo_atual = ctk.get_appearance_mode().lower()
        valor_inicial_tema = "Escuro" if modo_atual == "dark" else "Claro"

        self.seletor_tema = ctk.CTkSegmentedButton(
            container_central,
            values=["Claro", "Escuro"],
            height=30,
            corner_radius=10,
            font=("Segoe UI", 11, "bold"),
            fg_color=PALETA_BIBLIOTECA["card_bg"],
            border_width=1,
            selected_color=PALETA_BIBLIOTECA["primary"],
            selected_hover_color=PALETA_BIBLIOTECA["primary_hover"],
            unselected_color=PALETA_BIBLIOTECA["card_bg"],
            unselected_hover_color=PALETA_BIBLIOTECA["secondary_hover"],
            text_color=PALETA_BIBLIOTECA["text_main"],
            command=self.alternar_tema_biblioteca,
        )
        self.seletor_tema.set(valor_inicial_tema)
        self.seletor_tema.grid(row=0, column=0, sticky="e", pady=(0, 10))

        # Card principal
        card_login = ctk.CTkFrame(
            container_central,
            fg_color=PALETA_BIBLIOTECA["card_bg"],
            corner_radius=20,
            border_width=1,
            border_color=PALETA_BIBLIOTECA["card_border"],
        )
        card_login.grid(row=1, column=0, sticky="ew")
        card_login.columnconfigure(0, weight=1)

        # Cabeçalho centralizado
        ctk.CTkLabel(
            card_login,
            text="Bem-Vindo(a)",
            font=("Segoe UI", 24, "bold"),
            text_color=PALETA_BIBLIOTECA["text_main"],
            anchor="center",
        ).grid(row=0, column=0, padx=28, pady=(28, 2), sticky="ew")

        ctk.CTkLabel(
            card_login,
            text="Acesse sua conta da biblioteca",
            font=("Segoe UI", 12),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        ).grid(row=1, column=0, padx=28, pady=(0, 18), sticky="ew")

        # Campo ID
        id_main_text = ctk.CTkLabel(
            card_login,
            text="ID",
            font=("Segoe UI", 11, "bold"),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        )
        id_main_text.grid(row=2, column=0, padx=28, pady=(0, 4), sticky="ew")

        self.id_input = ctk.CTkEntry(
            card_login,
            placeholder_text="Digite seu ID",
            height=44,
            corner_radius=12,
            justify="center",
            fg_color=PALETA_BIBLIOTECA["entry_bg"],
            border_width=1.5,
            border_color=PALETA_BIBLIOTECA["entry_border"],
            text_color=PALETA_BIBLIOTECA["text_main"],
        )
        self.id_input.grid(row=3, column=0, padx=28, pady=(0, 14), sticky="ew")

        # Campo SENHA: wrapper com borda única e botão em coluna própria (sem sobreposição)
        senha_main_text = ctk.CTkLabel(
            card_login,
            text="SENHA",
            font=("Segoe UI", 11, "bold"),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        )
        senha_main_text.grid(row=4, column=0, padx=28, pady=(0, 4), sticky="ew")

        self._senha_wrapper = ctk.CTkFrame(
            card_login,
            fg_color=PALETA_BIBLIOTECA["entry_bg"],
            corner_radius=12,
            border_width=1.5,
            border_color=PALETA_BIBLIOTECA["entry_border"],
        )
        self._senha_wrapper.grid(row=5, column=0, padx=28, pady=(0, 12), sticky="ew")
        self._senha_wrapper.columnconfigure(0, weight=1)
        self._senha_wrapper.columnconfigure(1, weight=0)

        self.senha_input = ctk.CTkEntry(
            self._senha_wrapper,
            placeholder_text="Digite sua senha",
            show="*",
            height=42,
            corner_radius=10,
            border_width=0,
            fg_color="transparent",
            justify="center",
            text_color=PALETA_BIBLIOTECA["text_main"],
        )
        self.senha_input.grid(row=0, column=0, padx=(10, 4), pady=1, sticky="ew")

        self.mostrar_senha = ctk.BooleanVar(value=False)

        caixa_de_selecao = ctk.CTkButton(
            self._senha_wrapper,
            text="Ver",
            width=66,
            height=32,
            corner_radius=8,
            font=("Segoe UI", 11, "bold"),
            fg_color=PALETA_BIBLIOTECA["secondary_hover"],
            hover_color=PALETA_BIBLIOTECA["card_border"],
            text_color=PALETA_BIBLIOTECA["text_main"],
            command=lambda: self._alternar_visibilidade_senha(caixa_de_selecao),
        )
        caixa_de_selecao.grid(row=0, column=1, padx=(0, 6), pady=5)

        # Pill de erro (oculto até exibir_erro_login ser chamado)
        self.error_label = ctk.CTkLabel(
            card_login,
            text="",
            font=("Segoe UI", 12, "bold"),
            text_color=PALETA_BIBLIOTECA["error_text"],
            fg_color=PALETA_BIBLIOTECA["error_bg"],
            corner_radius=10,
            anchor="center",
            wraplength=340,
        )
        self.error_label.grid_remove()

        # Botão principal de acesso
        botao_main_acesso = ctk.CTkButton(
            card_login,
            text="Acessar",
            height=44,
            corner_radius=12,
            font=("Segoe UI", 14, "bold"),
            fg_color=PALETA_BIBLIOTECA["primary"],
            hover_color=PALETA_BIBLIOTECA["primary_hover"],
            text_color=PALETA_BIBLIOTECA["primary_text"],
            command=lambda: self.verificar_dados(),
        )
        botao_main_acesso.grid(row=7, column=0, padx=28, pady=(8, 24), sticky="ew")

        # Limpeza automática do erro ao digitar
        self.id_input.bind("<KeyRelease>", lambda _e: self.limpar_erro_login())
        self.senha_input.bind("<KeyRelease>", lambda _e: self.limpar_erro_login())

        # Bloco inferior
        bloco_inferior = ctk.CTkFrame(container_central, fg_color="transparent")
        bloco_inferior.grid(row=2, column=0, pady=(16, 0), sticky="ew")
        bloco_inferior.columnconfigure(0, weight=1)

        mensagem_cadastro1 = ctk.CTkLabel(
            bloco_inferior,
            text="Não possui Cadastro?",
            font=("Segoe UI", 13, "bold"),
            text_color=PALETA_BIBLIOTECA["text_main"],
            anchor="center",
        )
        mensagem_cadastro2 = ctk.CTkLabel(
            bloco_inferior,
            text="Realize o cadastro da nossa biblioteca",
            font=("Segoe UI", 12),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        )
        
        bloco_inferior = ctk.CTkFrame(container_central, fg_color="transparent")
        bloco_inferior.grid(row=2, column=0, pady=(16, 0), sticky="ew")
        bloco_inferior.columnconfigure(0, weight=1)

        mensagem_cadastro1 = ctk.CTkLabel(
            bloco_inferior,
            text="Não possui Cadastro?",
            font=("Segoe UI", 13, "bold"),
            text_color=PALETA_BIBLIOTECA["text_main"],
            anchor="center",
        )
        mensagem_cadastro2 = ctk.CTkLabel(
            bloco_inferior,
            text="Realize o cadastro da nossa biblioteca",
            font=("Segoe UI", 12),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        )
        botao_cadastro = ctk.CTkButton(
            bloco_inferior,
            text="Cadastrar-se",
            height=38,
            corner_radius=12,
            fg_color="transparent",
            border_width=1,
            border_color=PALETA_BIBLIOTECA["card_border"],
            text_color=PALETA_BIBLIOTECA["text_main"],
            hover_color=PALETA_BIBLIOTECA["secondary_hover"],
            command=lambda: self.acessar_cadastro(),
        )

        # Ações inferiores: voltar ao início do LibraSys
        acoes_rodape = ctk.CTkFrame(bloco_inferior, fg_color="transparent")
        acoes_rodape.pack(pady=(12, 0))

        botao_voltar_inicio = ctk.CTkButton(
            acoes_rodape,
            text="← Voltar ao início",
            height=34,
            corner_radius=10,
            font=("Segoe UI", 12, "bold"),
            fg_color="transparent",
            text_color=PALETA_BIBLIOTECA["text_muted"],
            hover_color=PALETA_BIBLIOTECA["secondary_hover"],
            command=lambda: print("a"),
        )
        botao_voltar_inicio.pack(ipadx=10)

        mensagem_cadastro1.pack()
        mensagem_cadastro2.pack(pady=(0, 8))
        botao_cadastro.pack(ipadx=16)
        acoes_rodape.pack(pady=(12, 0))
    
    def atualizar_tema(self):

        modo = ctk.get_appearance_mode()
        tema ="Escuro" if modo == "Dark" else "Claro"
        self.seletor_tema.set(tema)

    def alternar_tema_biblioteca(self, valor):
        modo = "dark" if valor == "Escuro" else "light"
        ctk.set_appearance_mode(modo)

    def _alternar_visibilidade_senha(self, botao_toggle):
        novo_estado = not self.mostrar_senha.get()
        self.mostrar_senha.set(novo_estado)
        self.alterar_senha(self.senha_input, self.mostrar_senha)
        botao_toggle.configure(
            text="Ocultar" if novo_estado else "Ver",
            fg_color=(
                self._paleta_login["entry_focus"]
                if novo_estado
                else self._paleta_login["secondary_hover"]
            ),
            text_color=(
                self._paleta_login["primary_text"]
                if novo_estado
                else self._paleta_login["text_main"]
            ),
        )

    def exibir_erro_login(self, mensagem, campo="ambos"):
        borda_erro = self._paleta_login["error_border"]
        if campo in ("id", "ambos"):
            self.id_input.configure(border_color=borda_erro)
        if campo in ("senha", "ambos"):
            self._senha_wrapper.configure(border_color=borda_erro)

        self.error_label.configure(text=f"⚠ {mensagem}")
        self.error_label.grid(row=6, column=0, padx=28, pady=(2, 8), sticky="ew")

    def limpar_erro_login(self):
        borda_normal = self._paleta_login["entry_border"]
        self.id_input.configure(border_color=borda_normal)
        self._senha_wrapper.configure(border_color=borda_normal)
        self.error_label.configure(text="")
        self.error_label.grid_remove()

    def alterar_senha(self, entrada, mostrar):
        entrada.configure(show="" if mostrar.get() else "*")

    def _restaurar_placeholders_login(self):
        placeholders = {
            self.id_input: "Digite seu ID",
            self.senha_input: "Digite sua senha",
        }
        for entry, texto in placeholders.items():
            entry.delete(0, "end")
            entry.configure(placeholder_text=texto)
        self.frame.focus_set()  # evita que o cursor esconda o placeholder logo na abertura

    def verificar_dados(self):
        
        dados = { 
            "matricula" : self.id_input.get(),
            "senha" : self.senha_input.get()
        }

        resultado = self.service.verificar(dados)  

        if resultado["sucesso"]:
            self.acessar_menu()
        else:
            self.exibir_erro_login(resultado["mensagem"])           
            


    def acessar_menu(self):
        self._restaurar_placeholders_login()
        self.controlador.navegar_MenuPrincipal()      

    def acessar_cadastro(self):
        self._restaurar_placeholders_login()
        self.controlador.navegar("Formulario_cadastro")

                

