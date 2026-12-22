import tkinter as tk
from modules.cliente import Cliente

class Login_service:
    def __init__(self,banco,criptografar):
        
        self.banco=banco
        self.criptografar=criptografar
        
    def verificar(self,dicionario_dados):
        self.dados = dicionario_dados.copy()
            
        try:
            if not len(self.dados["matricula"].strip())==11:
                return "error",1
                
            resultado = self.banco.buscar_one("SELECT SENHA FROM CUSTOMERS WHERE ID=?",(self.dados["matricula"],))
                
            if resultado == None:
                print("a")
                return "error",1
    
            senha_correta = self.criptografar.Verficar_Hash(resultado[0],self.dados["senha"])
            
            if senha_correta:
                informacoes = self.banco.buscar_one("SELECT First_Name, Last_Name, Cellphone, Email FROM CUSTOMERS WHERE ID=?",(self.dados["matricula"],))
                #self.controlador.cliente = Cliente(self.dados["matricula"],informacoes[0],informacoes[1],informacoes[2],informacoes[3])
                return "pass",0
            
            else:
                print("b")
                return "error",1
                
        except Exception as e:
            print(e)
            return "error",2   