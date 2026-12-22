import sqlite3
from datetime import datetime
import sys
from pathlib import Path


def CriarCaminho_recurso():
    if getattr(sys, "frozen", False):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent

class Banco():
    def __init__(self):
        self.conn = sqlite3.connect("biblioteca.db")
        self.cursor = self.conn.cursor()
        self.caminho = CriarCaminho_recurso()
        with open(f'{self.caminho}/tabelas.sql','r',encoding='utf-8') as arquivo_sql:
            comandos_sql=arquivo_sql.read()
        self.cursor.executescript(comandos_sql)    

    def fechar_conexao(self):
        self.conn.close()
        
    def executar(self,comando,parametro=()):
        self.cursor.execute(comando,parametro)
        self.conn.commit()

    def buscar_all(self,comando,parametro=()):
        self.cursor.execute(comando,parametro)
        return self.cursor.fetchall()

    def buscar_one(self,comando,parametro=()):
        self.cursor.execute(comando,parametro)
        return self.cursor.fetchone()     
    def bloqueio(self):
        self.cursor.execute("BEGIN IMMEDIATE") 
    
    def desfazer(self):
        self.conn.rollback()
