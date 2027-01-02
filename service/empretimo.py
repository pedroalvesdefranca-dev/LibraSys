from datetime import datetime, timedelta

class Emprestimo_Service:
    def __init__(self,banco):
        self.banco = banco
    
    def analisar_emprestimos(self,id_cliente):
            emprestimos = self.buscar_emprestimos_ativos(id_cliente)
            quantidade = len(emprestimos)
            
            dicionario = {
                "quantidade" : quantidade,
                "atrasado" : 0,
                "hoje" : 0,
                "proximo" : 0,
                }
            
            if quantidade == 0:
                return dicionario
            
            
            for (tempo,) in emprestimos:
                self.calcular_diferença(tempo,dicionario)
    
            return dicionario
    
    def buscar_emprestimos_ativos(self, id_cliente):
            sql = """
                SELECT data_devolucao_real
                FROM EMPRESTIMOS
                WHERE cliente_id = ? AND status = ?
            """
            return self.banco.buscar_all(sql, (id_cliente, "Ativo"))      
    
    def calcular_diferença(self,data_salva,dicionario):
            hoje = datetime.now().date()
            limite = timedelta(days=3)
            data_db = datetime.strptime(data_salva, "%Y-%m-%d").date()
            diferenca = data_db - hoje
    
            if diferenca<timedelta(0):
                dicionario["atrasado"]+=1
            elif diferenca==timedelta(0):
                dicionario["hoje"]+=1
            elif timedelta(0) < diferenca <= limite:
                dicionario["proximo"]+=1