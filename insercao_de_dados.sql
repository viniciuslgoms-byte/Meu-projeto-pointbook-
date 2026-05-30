-- USUÁRIOS
INSERT INTO usuarios (nome, senha, saldo) VALUES
('Carlos', '1234', 0.00),
('Vinicius', 'abcd', 0.00),
('Leonardo', '9999', 0.00);


-- LIVROS
INSERT INTO livros
(titulo, autor, descricao, genero, preco, paginas)
VALUES

(
'As Cinzas do Amanhã',
'Clara Valença',
'Em uma cidade coberta por fumaça eterna, uma jovem descobre mensagens escondidas nas cinzas que caem do céu.',
'Fantasia',
39.90,
312
),

(
'Circuito Vermelho',
'Renan Ferraz',
'Um programador encontra um código capaz de prever crimes antes que aconteçam.',
'Ficção Científica',
49.50,
280
),

(
'O Café da Rua 8',
'Helena Duarte',
'Entre cafés e cartas esquecidas, desconhecidos acabam mudando a vida uns dos outros.',
'Romance',
27.75,
198
);