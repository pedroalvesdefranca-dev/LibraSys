class Cliente:
    def __init__(self,):
        self.id = None
        self.nome = None
        self.sobrenome = None
        self.celular = None
        self.email = None

    def atualizar(self,id,nome,sobrenome,celular,email):
        self.id = id
        self.nome = nome 
        self.sobrenome = sobrenome
        self.celular = celular
        self.email = email    

    def resetar(self):
        self.id = None
        self.nome = None
        self.sobrenome = None
        self.celular = None
        self.email = None   

