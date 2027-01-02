import tkinter as tk
import customtkinter as ctk
from view.paleta_cores import PALETA_BIBLIOTECA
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
                  
        self._paleta_cadastro = PALETA_BIBLIOTECA

        self.frame.configure(fg_color=PALETA_BIBLIOTECA["bg_frame"])

        for i in range(self.NUM_LINHAS):
            self.frame.rowconfigure(i, weight=1)
        for j in range(self.NUM_COLUNAS):
            self.frame.columnconfigure(j, weight=1)

        # Faixa central responsiva (evita corte lateral em janelas estreitas)
        faixa_cadastro = ctk.CTkFrame(self.frame, fg_color="transparent")
        faixa_cadastro.grid(
            row=0,
            column=0,
            rowspan=self.NUM_LINHAS,
            columnspan=self.NUM_COLUNAS,
            sticky="nsew",
            padx=20,
            pady=20,
        )
        faixa_cadastro.columnconfigure(0, weight=1, minsize=0)
        faixa_cadastro.rowconfigure(0, weight=1)
        faixa_cadastro.rowconfigure(1, weight=0)

        # Card principal com rolagem interna para acomodar todos os campos
        card_cadastro = ctk.CTkScrollableFrame(
            faixa_cadastro,
            fg_color=PALETA_BIBLIOTECA["card_bg"],
            corner_radius=20,
            border_width=1,
            border_color=PALETA_BIBLIOTECA["card_border"],
            scrollbar_button_color=PALETA_BIBLIOTECA["entry_border"],
            scrollbar_button_hover_color=PALETA_BIBLIOTECA["primary"],
        )
        card_cadastro.grid(row=0, column=0, sticky="nsew")
        card_cadastro.columnconfigure(0, weight=1)

        # Cabeçalho centralizado
        titulo = ctk.CTkLabel(
            card_cadastro,
            text="Preencha Todos os campos a seguir",
            font=("Segoe UI", 21, "bold"),
            text_color=PALETA_BIBLIOTECA["text_main"],
            anchor="center",
        )
        titulo.grid(row=0, column=0, padx=24, pady=(20, 2), sticky="ew")

        ctk.CTkLabel(
            card_cadastro,
            text="Crie sua conta para ter acesso a plataforma LibraSys",
            font=("Segoe UI", 12),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        ).grid(row=1, column=0, padx=24, pady=(0, 18), sticky="ew")

        # Linha 1: Nome e Sobrenome lado a lado
        linha_nome = ctk.CTkFrame(card_cadastro, fg_color="transparent")
        linha_nome.grid(row=2, column=0, padx=24, pady=(0, 12), sticky="ew")
        linha_nome.columnconfigure(0, weight=1)
        linha_nome.columnconfigure(1, weight=1)

        m_nome = ctk.CTkLabel(
            linha_nome,
            text="Nome",
            font=("Segoe UI", 11, "bold"),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        )
        m_nome.grid(row=0, column=0, padx=(0, 6), pady=(0, 4), sticky="ew")

        self.nome = ctk.CTkEntry(
            linha_nome,
            placeholder_text="Digite seu Nome",
            height=42,
            corner_radius=12,
            justify="center",
            fg_color=PALETA_BIBLIOTECA["entry_bg"],
            border_width=1.5,
            border_color=PALETA_BIBLIOTECA["entry_border"],
            text_color=PALETA_BIBLIOTECA["text_main"],
        )
        self.nome.grid(row=1, column=0, padx=(0, 6), sticky="ew")

        m_sobrenome = ctk.CTkLabel(
            linha_nome,
            text="Sobrenome",
            font=("Segoe UI", 11, "bold"),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        )
        m_sobrenome.grid(row=0, column=1, padx=(6, 0), pady=(0, 4), sticky="ew")

        self.sobrenome = ctk.CTkEntry(
            linha_nome,
            placeholder_text="Digite seu Sobrenome Completo",
            height=42,
            corner_radius=12,
            justify="center",
            fg_color=PALETA_BIBLIOTECA["entry_bg"],
            border_width=1.5,
            border_color=PALETA_BIBLIOTECA["entry_border"],
            text_color=PALETA_BIBLIOTECA["text_main"],
        )
        self.sobrenome.grid(row=1, column=1, padx=(6, 0), sticky="ew")

        # Linha 2: Senha e Confirmar Senha
        linha_senha = ctk.CTkFrame(card_cadastro, fg_color="transparent")
        linha_senha.grid(row=3, column=0, padx=24, pady=(0, 12), sticky="ew")
        linha_senha.columnconfigure(0, weight=1)
        linha_senha.columnconfigure(1, weight=1)

        m_senha = ctk.CTkLabel(
            linha_senha,
            text="Crie sua senha (Mínimo de 5 caracteres)",
            font=("Segoe UI", 11, "bold"),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        )
        m_senha.grid(row=0, column=0, padx=(0, 6), pady=(0, 4), sticky="ew")

        self.senha = ctk.CTkEntry(
            linha_senha,
            placeholder_text="Digite a Senha (Mínimo 5 caracteres)",
            show="*",
            height=42,
            corner_radius=12,
            justify="center",
            fg_color=PALETA_BIBLIOTECA["entry_bg"],
            border_width=1.5,
            border_color=PALETA_BIBLIOTECA["entry_border"],
            text_color=PALETA_BIBLIOTECA["text_main"],
        )
        self.senha.grid(row=1, column=0, padx=(0, 6), sticky="ew")

        m_confirmar_senha = ctk.CTkLabel(
            linha_senha,
            text="Confirme Sua Senha",
            font=("Segoe UI", 11, "bold"),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        )
        m_confirmar_senha.grid(row=0, column=1, padx=(6, 0), pady=(0, 4), sticky="ew")

        self.confirmar_senha = ctk.CTkEntry(
            linha_senha,
            placeholder_text="Repita a Senha Criada",
            show="*",
            height=42,
            corner_radius=12,
            justify="center",
            fg_color=PALETA_BIBLIOTECA["entry_bg"],
            border_width=1.5,
            border_color=PALETA_BIBLIOTECA["entry_border"],
            text_color=PALETA_BIBLIOTECA["text_main"],
        )
        self.confirmar_senha.grid(row=1, column=1, padx=(6, 0), sticky="ew")

        # Toggle discreto para exibir/ocultar ambas as senhas
        self._cadastro_senha_visivel = ctk.BooleanVar(value=False)
        btn_toggle_senhas = ctk.CTkButton(
            card_cadastro,
            text="Mostrar senhas",
            height=30,
            corner_radius=8,
            font=("Segoe UI", 11, "bold"),
            fg_color="transparent",
            border_width=1,
            border_color=PALETA_BIBLIOTECA["card_border"],
            text_color=PALETA_BIBLIOTECA["text_muted"],
            hover_color=PALETA_BIBLIOTECA["secondary_hover"],
            command=lambda: self._alternar_senhas_cadastro(btn_toggle_senhas),
        )
        btn_toggle_senhas.grid(row=4, column=0, pady=(0, 12))

        # Celular
        m_celular = ctk.CTkLabel(
            card_cadastro,
            text="Celular (somente números deve conter o DDD)",
            font=("Segoe UI", 11, "bold"),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        )
        m_celular.grid(row=5, column=0, padx=24, pady=(0, 4), sticky="ew")

        self.celular = ctk.CTkEntry(
            card_cadastro,
            placeholder_text="(11) 9 1111-1111",
            height=42,
            corner_radius=12,
            justify="center",
            fg_color=PALETA_BIBLIOTECA["entry_bg"],
            border_width=1.5,
            border_color=PALETA_BIBLIOTECA["entry_border"],
            text_color=PALETA_BIBLIOTECA["text_main"],
        )
        self.celular.grid(row=6, column=0, padx=24, pady=(0, 12), sticky="ew")
        self.celular.bind("<KeyRelease>", self.formatar_telefone)

        # E-mail
        m_email = ctk.CTkLabel(
            card_cadastro,
            text="E-mail",
            font=("Segoe UI", 11, "bold"),
            text_color=PALETA_BIBLIOTECA["text_muted"],
            anchor="center",
        )
        m_email.grid(row=7, column=0, padx=24, pady=(0, 4), sticky="ew")

        self.email = ctk.CTkEntry(
            card_cadastro,
            placeholder_text="Digite um email Valido",
            height=42,
            corner_radius=12,
            justify="center",
            fg_color=PALETA_BIBLIOTECA["entry_bg"],
            border_width=1.5,
            border_color=PALETA_BIBLIOTECA["entry_border"],
            text_color=PALETA_BIBLIOTECA["text_main"],
        )
        self.email.grid(row=8, column=0, padx=24, pady=(0, 16), sticky="ew")

        # Pill de erro (oculto até exibir_erro_cadastro ser chamado)
        self.error_label = ctk.CTkLabel(
            card_cadastro,
            text="",
            font=("Segoe UI", 12, "bold"),
            text_color=PALETA_BIBLIOTECA["error_text"],
            fg_color=PALETA_BIBLIOTECA["error_bg"],
            corner_radius=10,
            anchor="center",
            wraplength=520,
        )
        self.error_label.grid_remove()

        # Botão principal de envio
        botao_de_finalizacao_cadastro = ctk.CTkButton(
            card_cadastro,
            text="Finalizar",
            height=44,
            corner_radius=12,
            font=("Segoe UI", 14, "bold"),
            fg_color=PALETA_BIBLIOTECA["primary"],
            hover_color=PALETA_BIBLIOTECA["primary_hover"],
            text_color=PALETA_BIBLIOTECA["primary_text"],
            command=lambda: self.Enviar_e_Validar_dados(),
        )
        botao_de_finalizacao_cadastro.grid(row=10, column=0, padx=24, pady=(4, 20), sticky="ew")

        # Limpeza automática do erro ao digitar
        for campo in (
            self.nome,
            self.sobrenome,
            self.senha,
            self.confirmar_senha,
            self.celular,
            self.email,
        ):
            campo.bind("<KeyRelease>", lambda _e, w=campo: self.limpar_erro_cadastro(w))

        # Bloco inferior com botão Voltar
        bloco_inferior = ctk.CTkFrame(faixa_cadastro, fg_color="transparent")
        bloco_inferior.grid(row=1, column=0, sticky="ew", pady=(12, 0))

        ctk.CTkButton(
            bloco_inferior,
            text="Voltar",
            height=38,
            corner_radius=12,
            font=("Segoe UI", 13, "bold"),
            fg_color="transparent",
            border_width=1,
            border_color=PALETA_BIBLIOTECA["card_border"],
            text_color=PALETA_BIBLIOTECA["text_main"],
            hover_color=PALETA_BIBLIOTECA["secondary_hover"],
            command=lambda: self.retornar_tela_inicial(),
        ).pack(side="right", ipadx=18)

    def _alternar_senhas_cadastro(self, botao):
        visivel = not self._cadastro_senha_visivel.get()
        self._cadastro_senha_visivel.set(visivel)
        caractere = "" if visivel else "*"
        self.senha.configure(show=caractere)
        self.confirmar_senha.configure(show=caractere)
        botao.configure(text="Ocultar senhas" if visivel else "Mostrar senhas")

    def exibir_erro_cadastro(self, mensagem, campos=()):
        borda_erro = self._paleta_cadastro["error_border"]
        for campo in campos:
            campo.configure(border_color=borda_erro)
        self.error_label.configure(text=f"⚠ {mensagem}")
        self.error_label.grid(row=9, column=0, padx=24, pady=(0, 12), sticky="ew")

    def limpar_erro_cadastro(self, campo=None):
        borda_normal = self._paleta_cadastro["entry_border"]
        if campo is not None:
            campo.configure(border_color=borda_normal)
        else:
            for w in (
                self.nome,
                self.sobrenome,
                self.senha,
                self.confirmar_senha,
                self.celular,
                self.email,
            ):
                w.configure(border_color=borda_normal)
        self.error_label.configure(text="")
        self.error_label.grid_remove()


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
        
    def _restaurar_placeholders_cadastro(self):
        campos = [
            (self.nome, "Digite seu Nome"),
            (self.sobrenome, "Digite seu Sobrenome Completo"),
            (self.senha, "Digite a Senha (Mínimo 5 caracteres)"),
            (self.confirmar_senha, "Repita a Senha Criada"),
            (self.celular, "(11) 9 1111-1111"),
            (self.email, "Digite um email Valido"),
        ]
        for entry, texto in campos:
            entry.delete(0, "end")
            entry.configure(placeholder_text=texto)
        self.frame.focus_set()

    def Enviar_e_Validar_dados(self):
        
        dados = {
            "nome":self.nome.get(),
            "sobrenome":self.sobrenome.get(),
            "celular" : self.celular.get(),
            "email": self.email.get(),
            "senha": self.senha.get(),
            "confirmacao_senha":self.confirmar_senha.get()
        }
        
        resultado = self.controlador.cadastrar_cliente(dados)

        if resultado["sucesso"]:
            self.ir_para_finalizacao()                    

        else:
            self.exibir_erro_cadastro(resultado["mensagem"])
            

        
    def ir_para_finalizacao(self):
       self._restaurar_placeholders_cadastro()
       self.controlador.navegar("Finalizacao_cadastro")
       
    def retornar_tela_inicial(self):
        self._restaurar_placeholders_cadastro()
        self.controlador.navegar("Login")



class Finalizacao_cadastro:
        def __init__(self,service,janela):
            self.frame = ctk.CTkFrame(janela)
            self.service = service
            self.controlador = None
            self.NUM_LINHAS=10
            self.NUM_COLUNAS=9
            self.criar_widgets()

        def mostrar(self):
            self.frame.pack(fill="both", expand=True)
        
        def ocultar(self):
            self.frame.pack_forget()

        def criar_widgets(self):
            self._paleta_cadastro = PALETA_BIBLIOTECA
            self.frame.configure(fg_color=PALETA_BIBLIOTECA["bg_frame"])

            for i in range(self.NUM_LINHAS):
                self.frame.rowconfigure(i, weight=1)
            for j in range(self.NUM_COLUNAS):
                self.frame.columnconfigure(j, weight=1)

            # Faixa central responsiva (evita corte em janelas estreitas)
            faixa_sucesso = ctk.CTkFrame(self.frame, fg_color="transparent")
            faixa_sucesso.grid(
                row=0,
                column=0,
                rowspan=self.NUM_LINHAS,
                columnspan=self.NUM_COLUNAS,
                sticky="ew",
                padx=24,
                pady=24,
            )
            faixa_sucesso.columnconfigure(0, weight=1)
            faixa_sucesso.columnconfigure(1, weight=0, minsize=380)
            faixa_sucesso.columnconfigure(2, weight=1)

            # Card de confirmação
            card_sucesso = ctk.CTkFrame(
                faixa_sucesso,
                fg_color=PALETA_BIBLIOTECA["card_bg"],
                corner_radius=22,
                border_width=1,
                border_color=PALETA_BIBLIOTECA["card_border"],
            )
            card_sucesso.grid(row=0, column=1, sticky="ew")
            card_sucesso.columnconfigure(0, weight=1)

            # Selo de confirmação
            selo_status = ctk.CTkLabel(
                card_sucesso,
                text="✓ CONTA ATIVADA",
                font=("Segoe UI", 11, "bold"),
                text_color=PALETA_BIBLIOTECA["success_text"],
                fg_color=PALETA_BIBLIOTECA["success_bg"],
                corner_radius=999,
                padx=14,
                pady=5,
            )
            selo_status.grid(row=0, column=0, pady=(28, 12))

            texto1 = ctk.CTkLabel(
                card_sucesso,
                text="CADASTRO REALIZADO COM SUCESSO",
                font=("Segoe UI", 19, "bold"),
                text_color=PALETA_BIBLIOTECA["text_main"],
                anchor="center",
                wraplength=340,
            )
            texto1.grid(row=1, column=0, padx=24, pady=(0, 6), sticky="ew")

            texto2 = ctk.CTkLabel(
                card_sucesso,
                text="SEU NUMERO DE MATRICULA É:",
                font=("Segoe UI", 11, "bold"),
                text_color=PALETA_BIBLIOTECA["text_muted"],
                anchor="center",
            )
            texto2.grid(row=2, column=0, padx=24, pady=(4, 8), sticky="ew")

            # Caixa de destaque para a matrícula (mantém self.label_matricula)
            caixa_matricula = ctk.CTkFrame(
                card_sucesso,
                fg_color=PALETA_BIBLIOTECA["entry_bg"],
                corner_radius=14,
                border_width=1.5,
                border_color=PALETA_BIBLIOTECA["primary"],
            )
            caixa_matricula.grid(row=3, column=0, padx=28, pady=(0, 10), sticky="ew")
            caixa_matricula.columnconfigure(0, weight=1)

            self.label_matricula = ctk.CTkLabel(
                caixa_matricula,
                text="(  )",
                font=("Consolas", 24, "bold"),
                text_color=PALETA_BIBLIOTECA["success_text"],
                anchor="center",
            )
            self.label_matricula.grid(row=0, column=0, padx=16, pady=14, sticky="ew")

            ctk.CTkLabel(
                card_sucesso,
                text="Guarde esse número para entrar como cliente no LibraSys.",
                font=("Segoe UI", 12),
                text_color=PALETA_BIBLIOTECA["text_muted"],
                anchor="center",
                wraplength=320,
            ).grid(row=4, column=0, padx=24, pady=(0, 18), sticky="ew")

            # Botão para copiar a matrícula sem depender de seleção manual
            self.btn_copiar_matricula = ctk.CTkButton(
                card_sucesso,
                text="Copiar matrícula",
                height=36,
                corner_radius=10,
                font=("Segoe UI", 12, "bold"),
                fg_color="transparent",
                border_width=1,
                border_color=PALETA_BIBLIOTECA["card_border"],
                text_color=PALETA_BIBLIOTECA["text_main"],
                hover_color=PALETA_BIBLIOTECA["secondary_hover"],
                command=self._copiar_matricula_sucesso,
            )
            self.btn_copiar_matricula.grid(row=5, column=0, padx=28, pady=(0, 10), sticky="ew")

            ctk.CTkButton(
                card_sucesso,
                text="Retornar ao login",
                height=44,
                corner_radius=12,
                font=("Segoe UI", 13, "bold"),
                fg_color=PALETA_BIBLIOTECA["primary"],
                hover_color=PALETA_BIBLIOTECA["primary_hover"],
                text_color=PALETA_BIBLIOTECA["primary_text"],
                command=lambda: self.retornar_tela_inicial(),
            ).grid(row=6, column=0, padx=28, pady=(0, 26), sticky="ew")

        def _copiar_matricula_sucesso(self):
            matricula = self.label_matricula.cget("text").strip().strip("()")
            if not matricula:
                return

            self.frame.clipboard_clear()
            self.frame.clipboard_append(matricula)

            # Cancela um timer anterior se o usuário clicar novamente antes de 2s
            timer_atual = getattr(self, "_timer_copiar_matricula", None)
            if timer_atual is not None:
                try:
                    self.frame.after_cancel(timer_atual)
                except ValueError:
                    pass

            # Feedback visual temporário no botão
            if hasattr(self, "btn_copiar_matricula") and self.btn_copiar_matricula.winfo_exists():
                self.btn_copiar_matricula.configure(
                    text="Copiado!",
                    border_color=self._paleta_cadastro["primary"],
                    text_color=self._paleta_cadastro["primary"],
                )
                self._timer_copiar_matricula = self.frame.after(
                    2000, self._restaurar_botao_copiar_matricula
                )

        def _restaurar_botao_copiar_matricula(self):
            self._timer_copiar_matricula = None
            if hasattr(self, "btn_copiar_matricula") and self.btn_copiar_matricula.winfo_exists():
                self.btn_copiar_matricula.configure(
                    text="Copiar matrícula",
                    border_color=self._paleta_cadastro["card_border"],
                    text_color=self._paleta_cadastro["text_main"],
                )

        def atualizar_label_matricula(self,matricula):
            self.label_matricula.configure(text = f"({matricula})")
        
        def retornar_tela_inicial(self):
            self.controlador.navegar("Login")     

                
            