CREATE DATABASE IF NOT EXISTS ProjetoExpotec_POINTBOOK_unifecaf;
USE ProjetoExpotec_POINTBOOK_unifecaf;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100),
    senha VARCHAR(100),
    saldo DECIMAL(10,2)
);

CREATE TABLE livros (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(100),
    autor VARCHAR(100),
    descricao TEXT,
    genero VARCHAR(50),
    preco DECIMAL(10,2),
    paginas INT
);

CREATE TABLE compras (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT,
    livro_id INT,
    data_compra DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (livro_id) REFERENCES livros(id)
);

CREATE TABLE extrato (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT,
    descricao TEXT,

    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);