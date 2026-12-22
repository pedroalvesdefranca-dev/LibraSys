CREATE TABLE IF NOT EXISTS CUSTOMERS (
    ID Varchar(15)  PRIMARY KEY,
    SENHA Varchar(255) NOT NULL,
    First_Name Varchar(255) NOT NULL,
    Last_Name Varchar(255) NOT NULL,
    Cellphone Varchar(255) NOT NULL,
    Email Varchar(255) NOT NULL,
    Registration_Date DATE NOT NULL
);

CREATE TABLE IF NOT EXISTS BOOKS (
   Codigo INTEGER PRIMARY KEY AUTOINCREMENT,
   Name Varchar(255) NOT NULL,
   volume Varchar(255) not NULL,
   genero Varchar(255) not NULL,
   autor Varchar(255) not NULL,
   editora Varchar(255) not NULL,
   rastreio Varchar(255) not NULL
);

CREATE TABLE IF NOT EXISTS EMPRESTIMOS(
    EMPRESTIMO_ID INTEGER PRIMARY KEY,
    ID not NULL,
    Codigo not NULL,
    Data_emprestimo datetime not NULL, 
    Data_devolução datetime Check (Data_devolução>Data_emprestimo OR Data_devolução IS NULL),
    Status Varchar(255) not NULL,
    CONSTRAINT fk_id FOREIGN KEY (ID) REFERENCES CUSTOMERS(ID),
    CONSTRAINT fk_codigo FOREIGN KEY (Codigo) REFERENCES BOOKS(Codigo) 
);

CREATE TABLE IF NOT EXISTS AVISOS(
    Titulo TEXT not NULL,
    Conteudo TEXT not NULL,
    Data_de_postagem DATE NOT NULL
);

CREATE TABLE IF NOT EXISTS CONTADOR_MATRICULA(
    ano INTEGER PRIMARY KEY,
    ultimo_numero INTEGER NOT NULL
)