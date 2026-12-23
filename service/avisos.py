class Aviso_Service:

    def __init__(self, banco):
        self.banco = banco

    def buscar_avisos(self):
        sql = """
            SELECT Titulo, Conteudo, Data
            FROM AVISOS
        """
        return self.banco.buscar_all(sql)