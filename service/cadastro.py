class Cadastramento_service:
    def __init__(self,validacao,banco,criptografar,matricula):
        
        self.validacao = validacao
        self.banco = banco
        self.criptografar = criptografar
        self.matricula = matricula
        self.id = None
    
    def validar(self,dicionario_dados):

        self.dados = dicionario_dados.copy()
        self.formatar()

        try:
            if not self.validacao.Verificar_Nome(self.dados["nome"]):
                return "error",1
            if not self.validacao.Verificar_Sobrenome(self.dados["sobrenome"]):
                return "error",2
            if not self.validacao.Verificar_Celular(self.dados["celular"]):
                return "error",3
            if not self.validacao.Verificar_Email(self.dados["email"]):
                return "error",4
            if not self.validacao.Verificar_Senha(self.dados["senha"]):
                return "error",5
            if not self.validacao.Verificar_Senha_Repetida(self.dados["senha"],self.dados["confirmacao_senha"]):
                return "error",6 
        except Exception as e:
             print(e)
             return "error",7
             
        
        return self.salvar_dados()         

    def formatar(self):
        for chave in self.dados:
            if chave!="senha" and chave!="confirmacao_senha":
                    self.dados[f"{chave}"] = self.dados[f"{chave}"].strip()
        
        self.dados["sobrenome"] = " ".join(self.dados["sobrenome"].split()).lower()
        self.dados["nome"] = self.dados["nome"].lower()

    def salvar_dados(self):
        try:

            nova_senha = self.criptografar.Criar_Hash(self.dados["senha"])
            self.id = self.matricula.gerar_matricula()
            
            if not nova_senha:
                print("criptograi")
                return "error",8
            if not self.id:
                print("gerador")
                return "error",8
        
        except Exception as e:
            print(e)
            return "error",8
        
        try:
            self.banco.executar('''INSERT INTO CUSTOMERS (ID,SENHA,First_name,Last_name,Cellphone,Email,Registration_Date) 
                        VALUES (?,?,?,?,?,?,DATE('now'));''',(self.id,nova_senha,self.dados["nome"],self.dados["sobrenome"],
                        self.dados["celular"],self.dados["email"]))
        except Exception as e:
            self.banco.desfazer()
            print(e)
            return "error",9

        return "pass",self.id


class Regras_de_Validacao_Cadastro:
    def __init__(self):
        pass

    def Verificar_Nome(self,nome):
        return nome.isalpha()
    
    def Verificar_Sobrenome(self,sobrenome):
        sobrenome=sobrenome.split()
        
        if not sobrenome:
            return False
        
        for nome in sobrenome:
            if not nome.isalpha():
                return False
        return True    
    
    def Verificar_Celular(self,numero):
        caracteres_indesejados=str.maketrans("",""," ()-")
        numero_limpo=numero.translate(caracteres_indesejados)
        if numero_limpo.isdigit():
            if len(numero_limpo)==11:
                return True
            else:
                return False
        else:
            return False    
    
    def Verificar_Senha(self,senha):
        if len(senha)>=5:
            return True
        else:
            return False
        
    def Verificar_Senha_Repetida(self,senha,senha_repetida):
        return senha_repetida==senha   
        
    def Verificar_Email(self,email):
        if "@" in email:
            return True
        else:
            return False
        

