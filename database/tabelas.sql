PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS CLIENTES (
    id VARCHAR(15) PRIMARY KEY,
    senha_hash VARCHAR(255) NOT NULL,
    nome VARCHAR(255) NOT NULL,
    sobrenome VARCHAR(255) NOT NULL,
    celular VARCHAR(20) NOT NULL,
    email VARCHAR(255) NOT NULL,
    data_cadastro DATE NOT NULL
);

CREATE TABLE IF NOT EXISTS LIVROS (
    codigo INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo VARCHAR(255) NOT NULL,
    volume VARCHAR(255),
    genero VARCHAR(255) NOT NULL,
    autor VARCHAR(255) NOT NULL,
    editora VARCHAR(255) NOT NULL,
    arquivo_capa VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS EMPRESTIMOS (
    emprestimo_id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id VARCHAR(15) NOT NULL,
    livro_codigo INTEGER NOT NULL,

    data_emprestimo DATETIME NOT NULL,
    data_devolucao_prevista DATETIME NOT NULL,
    data_devolucao_real DATETIME,

    status VARCHAR(30) NOT NULL DEFAULT 'Ativo',

    renovacoes_disponiveis INTEGER NOT NULL DEFAULT 2
        CHECK (renovacoes_disponiveis >= 0),

    renovacoes_realizadas INTEGER NOT NULL DEFAULT 0
        CHECK (renovacoes_realizadas >= 0),

    CONSTRAINT ck_emprestimo_datas
        CHECK (data_devolucao_prevista > data_emprestimo),

    CONSTRAINT ck_devolucao_real
        CHECK (
            data_devolucao_real IS NULL
            OR data_devolucao_real >= data_emprestimo
        ),

    CONSTRAINT fk_emprestimos_cliente
        FOREIGN KEY (cliente_id) REFERENCES CLIENTES(id),

    CONSTRAINT fk_emprestimos_livro
        FOREIGN KEY (livro_codigo) REFERENCES LIVROS(codigo)
);

CREATE TABLE IF NOT EXISTS AVISOS (
    aviso_id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    conteudo TEXT NOT NULL,
    data_publicacao DATE NOT NULL,
    ativo INTEGER NOT NULL DEFAULT 1
        CHECK (ativo IN (0, 1))
);

CREATE TABLE IF NOT EXISTS CONTADOR_MATRICULA (
    ano INTEGER PRIMARY KEY,
    ultimo_numero INTEGER NOT NULL
        CHECK (ultimo_numero >= 0)
);

CREATE INDEX IF NOT EXISTS idx_emprestimos_cliente
    ON EMPRESTIMOS(cliente_id);

CREATE INDEX IF NOT EXISTS idx_emprestimos_status
    ON EMPRESTIMOS(status);

CREATE INDEX IF NOT EXISTS idx_emprestimos_livro
    ON EMPRESTIMOS(livro_codigo);
