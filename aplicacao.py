import customtkinter as ctk
from database.connection import Banco
from tools.tools import *
from service.cadastro import *
from service.login import *
from view.cadastro import *
from view.login import *
from view.Menu.menu import *
from view.Menu.tela_inicio import *
from controller.controller_cliente import *


class Aplicacao:
    def __init__(self):
        
        ############################################
        self.janela = ctk.CTk()
        self.janela.title("Biblioteca")
        self.janela.geometry("800x600") 
        #########################################
        banco = Banco()
        criptografia = Criptografia()
        gerador_matricula = Gerardor_matricula(banco)
        cliente = Cliente()
        ###########################################
        validador = Regras_de_Validacao_Cadastro()
        login_service = Login_service(banco,criptografia,cliente)
        cadastramento_service = Cadastramento_service(validador,banco,criptografia,gerador_matricula)
        #############################################################################################
        formulario_cadastro = Formulario_cadastro(cadastramento_service,self.janela)
        finalizacao_cadastro = Finalizacao_cadastro(cadastramento_service,self.janela)
        tela_login = Login_view(login_service,self.janela)
        menu = MenuPrincipal(self.janela)
        inicio_menu = Tela_Inicio_Menu(menu.arearolavel.frame_rolavel,cliente)
        ######################################################
        Views = {
            "Login" : tela_login,
            "Formulario_cadastro" : formulario_cadastro,
            "Finalizacao_cadastro" : finalizacao_cadastro,
            "Inicio_menu" : inicio_menu
        }
        #############################################
        self.controlador = Controller(Views,menu,cliente)
        for view in Views.values():
            view.controlador = self.controlador
        

    def Iniciar(self):        
        self.controlador.navegar("Login")
        self.janela.mainloop()
        
        