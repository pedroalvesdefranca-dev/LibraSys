class Cliente:
    def __init__(self,):
        self.id = None
        self.nome = None
        self.sobrenome = None
        self.celular = None
        self.email = None

    def atualizar(self,id,nome,sobrenome,celular,email):
        if id != None:
            self.id = id

        if nome != None:
            self.nome = nome

        if sobrenome != None:     
            self.sobrenome = sobrenome

        if celular != None:    
            self.celular = celular

        if email != None:    
            self.email = email    

    def resetar(self):
        self.id = None
        self.nome = None
        self.sobrenome = None
        self.celular = None
        self.email = None  

    def enviar_informacoes(self):
        return {
            "id" : self.id,
            "nome" : self.nome,
            "sobrenome" : self.sobrenome,
            "celular" : self.celular,
            "email" : self.email
        }     

