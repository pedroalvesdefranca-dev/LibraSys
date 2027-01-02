import tkinter as tk
from modules.cliente import Cliente

class Login_service:
    def __init__(self,banco,criptografar,cliente):
        
        self.banco=banco
        self.criptografar=criptografar
        self.cliente = cliente
        
    def verificar(self,dicionario_dados):
        dados = dicionario_dados.copy()
            
        try:
            if not len(dados["matricula"].strip())==11:
                return {
                "sucesso": False,
                "erro": "Senha Invalida",
                "mensagem": "Usuario/Senha invalido(s)"
            }  
                
            resultado = self.banco.buscar_one("SELECT senha_hash FROM CLIENTES WHERE id=?",(dados["matricula"],))
                
            if resultado == None:
                return {
                "sucesso": False,
                "erro": "Id invalido",
                "mensagem": "Usuario/Senha invalido(s)"
            }  
    
            senha_correta = self.criptografar.verificar_hash(resultado[0],dados["senha"])
            
            if senha_correta:
                sql = "SELECT nome, sobrenome, celular, email FROM CLIENTES WHERE id=?"
                informacoes = self.banco.buscar_one(sql,(dados["matricula"],))
                self.cliente.atualizar(dados["matricula"],informacoes[0],informacoes[1],informacoes[2],informacoes[3]) 
                return {
                "sucesso": True,
                "erro": None,
                "mensagem": "Usuario e Senha Validos"
            }  
            
            else:
                return {
                "sucesso": False,
                "erro": "Senha Incorreta",
                "mensagem": "Usuario/Senha invalido(s)"
            }  
                
        except Exception as e:
            print(e)
            return {
                "sucesso": False,
                "erro": "Problema no gerador de Matricula",
                "mensagem": "ERRO INESPERADO"
            }     