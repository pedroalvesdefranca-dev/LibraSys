class Cadastramento_service:
    def __init__(self,validacao,banco,criptografar,matricula):
        
        self.validacao = validacao
        self.banco = banco
        self.criptografar = criptografar
        self.matricula = matricula
        self.id = None
    
    def validar(self,dicionario_dados):

        dados = dicionario_dados.copy()

        self.formatar(dados)

        validacoes = {
                    "nome": self.validacao.verificar_nome,
                    "sobrenome": self.validacao.verificar_sobrenome,
                    "celular": self.validacao.verificar_celular,
                    "email": self.validacao.verificar_email,
                    "senha" : self.validacao.verificar_senha,
                }
        
        for campo,verificacao in validacoes.items():
            if not verificacao(dados[f"{campo}"]):
                return {
                    "sucesso": False,
                    "erro": f"{campo}_invalido",
                    "mensagem": f"O campo {campo} informado é inválido."
                }

        if not self.validacao.verificar_senha_repetida(dados["senha"],dados["confirmacao_senha"]):
            return {
                    "sucesso": False,
                    "erro": "confirmacao_invalido",
                    "mensagem": f"Confirmacao Senha inválido."
                }   
        
        return self.salvar_dados(dados)         

    def formatar(self,dados):
        for chave in dados:
            if chave!="senha" and chave!="confirmacao_senha":
                    dados[f"{chave}"] = dados[f"{chave}"].strip()
        
        dados["sobrenome"] = " ".join(dados["sobrenome"].split()).lower()
        dados["nome"] = " ".join(dados["nome"].split()).lower()

    def salvar_dados(self,dados):

        nova_senha = self.criptografar.criar_hash(dados["senha"])
            
        if not nova_senha:
            return {
                "sucesso": False,
                "erro": "senha_invalida",
                "mensagem": "DSA"
            }
            
        self.id = self.matricula.gerar_matricula()
            
        if not self.id:
            return {
                "sucesso": False,
                "erro": "Problema no gerador de Matricula",
                "mensagem": "ERRO INESPERADO"
            }  
        
        try:
            sql = '''INSERT INTO CLIENTES (id,senha_hash,nome,sobrenome,celular,email,data_cadastro) 
                VALUES (?,?,?,?,?,?,DATE('now'));'''
            
            self.banco.executar(sql,(self.id,nova_senha,dados["nome"],dados["sobrenome"],
                        dados["celular"],dados["email"]))
        except Exception as e:
            self.banco.desfazer()
            
            return {
                "sucesso": False,
                "erro": "Problema no gerador de Matricula",
                "mensagem": "ERRO INESPERADO NO BANCO DE DADOS"
            }  

        return {
                "sucesso": True,
                "erro": None,
                "mensagem": "Cadastro Realizado com Sucesso"
            }  
