class Aviso_Service:

    def __init__(self, banco):
        self.banco = banco

    def buscar_avisos(self):
        sql = """
            SELECT titulo, conteudo, data_publicacao
            FROM AVISOS
        """
        return self.banco.buscar_all(sql)