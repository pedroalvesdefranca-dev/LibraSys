from tools.tools import MatcherService
class Arcevo_Service:
    def __init__(self,banco):
        self.banco = banco
        self.buscador = MatcherService()
        self.lista = None
        self.lista_titulos = None
        self.lista_titulos_normalizados = None
        self.lista_id = None
        self.versao = -1

        pass
    
    def buscar_informacoes_livro(self,livro):
        try:
            
            dicionario = {
                "titulo" : None,
                "genero" : None,
                "volume" : None,
                "autor" : None,
                "editora" : None
            }

            sql = """     
                    SELECT Titulo,Genero,Volume,Autor,Editora 
                    FROM LIVROS WHERE ID = ?
                """
            informacoes = self.banco.buscar_one(sql,(livro,))
            
            if informacoes == None:
                return dicionario

            i=0
            for chaves in dicionario:
                dicionario[chaves] = informacoes[i]
                i+=1

            return dicionario    

        except:
            pass    

    def atualizar_acervo_service(self):
        sql = """
            SELECT ID,TITULO,TITULO_NORMALIZADO FROM LIVROS      
        """
        self.lista = self.banco.buscar_all(sql)
        self.lista_id = [lista[0] for lista in self.lista]
        self.lista_titulos = [lista[1] for lista in self.lista]
        self.lista_titulos_normalizados = [lista[2] for lista in self.lista]
        self.buscador.construir_matcher(self.lista_titulos_normalizados)
    
    def verificar_versao(self):
        versao_atual = self.obter_versao()

        if versao_atual != self.versao:
            self.atualizar_acervo_service()

        

    def obter_versao(self):
        sql = """
            SELECT VERSAO
            FROM CONTROLE_ACERVO
            WHERE ID = ?
        """

        resultado = self.banco.buscar_one(sql, (1,))

        return resultado[0]
    
    def  buscar_titulo_livro(self,nome):
        self.verificar_versao()
        resultado = self.buscador.buscar(nome)

        if not resultado:
            pass 
        


                