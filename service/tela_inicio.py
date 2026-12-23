
class Inicio_Service:

    def __init__(self, emprestimo_service, aviso_service):
        self.emprestimo_service = emprestimo_service
        self.aviso_service = aviso_service

    def buscar_dados_inicio(self, id_cliente):

        emprestimos = self.emprestimo_service.analisar_emprestimos(id_cliente)
        avisos = self.aviso_service.buscar_avisos()

        return {
            "emprestimos": emprestimos,
            "avisos": avisos
        }   


   