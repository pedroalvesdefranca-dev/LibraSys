class Controller:
    
    def __init__(self,telas,menu,cliente,service):
        self.telas = telas
        self.menu = menu
        self.cliente = cliente
        self.cadastro_service = service
        

    def navegar(self, tela_alvo):
        for tela in list(self.telas.values()):
            frame = getattr(tela, "frame", None)
            if frame is not None and frame.winfo_exists():
                tela.ocultar()

        proxima = self.telas.get(tela_alvo)
        if proxima is not None:
            proxima.mostrar()
    

    def navegar_MenuPrincipal(self):
        self.navegar(None)
        self.menu.entrar()   
         

    def sair_MenuPrincipal(self):
        self.cliente.resetar()
        self.navegar("Login")    

    def cadastrar_cliente(self,dados):
        resultado = self.cadastro_service.validar(dados)
        
        if resultado["sucesso"]:
            self.telas["Finalizacao_cadastro"].atualizar_label_matricula(resultado["matricula"])
        
        return resultado
        
        
        
        