
class Configuracao_Service:
    
    def __init__(self,banco,cliente,criptografia,validacao):
        self.banco = banco
        self.cliente = cliente
        self.criptografia = criptografia
        self.validacao = validacao

    def analisar_dados(self, dados):

        self.formatar(dados)

        dados_novos = {
            "nome": None,
            "sobrenome": None,
            "celular": None,
            "email": None
        }

        validacoes = {
            "nome": self.validacao.verificar_nome,
            "sobrenome": self.validacao.verificar_sobrenome,
            "celular": self.validacao.verificar_celular,
            "email": self.validacao.verificar_email
        }

        for campo, verificar in validacoes.items():

            if dados[campo] != getattr(self.cliente, campo):

                if not verificar(dados[campo]):
                    return {
                        "sucesso": False,
                        "erro": f"{campo}_invalido",
                        "mensagem": f"O campo {campo} informado é inválido."
                    }

                dados_novos[campo] = dados[campo]

        return self.atualizar_dados(dados_novos)

    def formatar(self,dados):
        for chave in dados:
            dados[f"{chave}"] = dados[f"{chave}"].strip()
            
        dados["sobrenome"] = " ".join(dados["sobrenome"].split()).lower()
        dados["nome"] = " ".join(dados["nome"].split()).lower()

    def atualizar_dados(self, dados_atualizados):

        try:
            campos = []
            valores = []

            for chave, valor in dados_atualizados.items():
                if valor is not None:
                    campos.append(f"{chave} = ?")
                    valores.append(valor)

            if not campos:
                return {
                    "sucesso": False,
                    "erro": "nenhuma_alteracao",
                    "mensagem": "Nenhum dado foi alterado."
                }

            sql = f"""
                UPDATE CLIENTES
                SET {", ".join(campos)}
                WHERE id = ?
            """

            valores.append(self.cliente.id)

            self.banco.executar(sql, tuple(valores))

            self.cliente.atualizar(None,
             dados_atualizados["nome"],dados_atualizados["sobrenome"],
             dados_atualizados["celular"],dados_atualizados["email"])

            return {
                "sucesso": True,
                "erro": None,
                "mensagem": "Dados atualizados com sucesso."
            } 
                

        except Exception:
            self.banco.desfazer()

            return {
                "sucesso": False,
                "erro": "erro_banco",
                "mensagem": "Não foi possível atualizar os dados."
            }

    def atualizar_senha(self, dados):

        try:
            sql = """SELECT senha_hash FROM CLIENTES
                    WHERE id = ?"""

            resultado = self.banco.buscar_one(sql, (self.cliente.id,))

            if resultado is None:
                return {
                    "sucesso": False,
                    "erro": "cliente_nao_encontrado",
                    "mensagem": "Cliente não encontrado."
                }

            if not self.criptografia.verificar_hash(
                resultado[0], dados["senha_atual"]
            ):
                return {
                    "sucesso": False,
                    "erro": "senha_atual_incorreta",
                    "mensagem": "A senha atual está incorreta."
                }

            if not self.validacao.verificar_senha(dados["senha_nova"]):
                return {
                    "sucesso": False,
                    "erro": "senha_invalida",
                    "mensagem": "A nova senha não atende aos requisitos."
                }

            if not self.validacao.verificar_senha_repetida(
                dados["senha_nova"], dados["confirmacao_senha"]
            ):
                return {
                    "sucesso": False,
                    "erro": "senhas_diferentes",
                    "mensagem": "As senhas informadas não coincidem."
                }
            
            if self.validacao.verificar_senha_repetida(
                dados["senha_atual"],dados["senha_nova"]
            ):
                return {
                    "sucesso": False,
                    "erro": "senhas_nova_identica_atual",
                    "mensagem": "A Nova Senha Não Pode ser Identica a Atual."
                                }
                
            nova_senha = self.criptografia.criar_hash(dados["senha_nova"])

            if not nova_senha:
                return {
                    "sucesso": False,
                    "erro": "erro_criptografia",
                    "mensagem": "Não foi possível atualizar a senha."
                }

            sql = """
                UPDATE CLIENTES
                SET senha_hash = ?
                WHERE id = ?
            """
            self.banco.executar(sql,(nova_senha,self.cliente.id))

            return {
                "sucesso": True,
                "erro": None,
                "mensagem": "Dados atualizados com sucesso."
            } 

        except Exception:
            self.banco.desfazer()

            return {
                "sucesso": False,
                "erro": "erro_banco",
                "mensagem": "Erro no banco de dados."
            }

    def consultar_dados_salvos(self):
        return self.cliente.enviar_informacoes()    