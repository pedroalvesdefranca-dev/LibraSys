class Cliente:
    def __init__(self, nome, sobrenome,celular, email, id=None):
        self.id = id
        self.nome = nome
        self.sobrenome = sobrenome
        self.celular = celular
        self.email = email