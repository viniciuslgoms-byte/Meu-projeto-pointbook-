import tkinter as tk
import time
from conexao import conectar, fechar_conexao
conexao = conectar()
cursor = conexao.cursor(dictionary=True)

cashback_porcentagem = 10

# =========================================

def login():

    nome = usuario.get()
    senha_digitada = senha.get()

    sql = 'SELECT * FROM usuarios WHERE nome = %s AND senha = %s'
    valores = (nome, senha_digitada)

    cursor.execute(sql, valores)

    usuario_logado = cursor.fetchone()

        
    if usuario_logado:

        conta = float(usuario_logado['saldo'])

        print('Login realizado!')
        time.sleep(1)

        janela.destroy()

        opcao = None

        while opcao != '0':

            print()
            print('========================================')
            print('              POINTBOOK')
            print('========================================')
            print()
            print('========== ÁREA DO USUÁRIO ==========')
            print('1 - Ver livros')
            print('2 - Buscar livro')
            print('3 - Comprar livro')
            print()
            print('========= ÁREA FINANCEIRA =========')
            print('4 - Ver meus livros')
            print('5 - Depositar dinheiro')
            print('6 - Ver saldo')
            print('7 - Ver extrato')
            print()
            print('====== ÁREA ADMINISTRATIVA ======')
            print('8 - Adicionar livro')
            print('9 - Atualizar livro')
            print('10 - Remover livro')
            print()
            print('11 - Editar conta')
            print('12 - Deletar conta')
            print()
            print()
            print('0 - Sair')

            print('========================================')
            print()

            opcao = input('Escolha uma opção: ')

            # =========================================

            if opcao == '1':

                cursor.execute('SELECT * FROM livros')

                Livros = cursor.fetchall()

                for livro in Livros:

                    print()
                    print('=================================')
                    print(f"~~~ {livro['titulo']} ~~~")
                    print()
                    print(f"Autor: {livro['autor']}")
                    print(f"Gênero: {livro['genero']}")
                    print(f"Páginas: {livro['paginas']}")
                    print(f"Preço: R$ {livro['preco']:.2f}")
                    print()
                    print(livro['descricao'])
                    print('=================================')

                input('Pressione Enter para continuar...')

            # =========================================

            elif opcao == '2':

                buscar = input('Digite o título do livro: ')

                cursor.execute('SELECT * FROM livros WHERE LOWER(titulo) = LOWER(%s)', (buscar,))

                livro = cursor.fetchone()

                if livro:

                    print()
                    print('=================================')
                    print(f"~~~ {livro['titulo']} ~~~")
                    print()
                    print(f"Autor: {livro['autor']}")
                    print(f"Gênero: {livro['genero']}")
                    print(f"Páginas: {livro['paginas']}")
                    print(f"Preço: R$ {livro['preco']:.2f}")
                    print()
                    print(livro['descricao'])
                    print('=================================')

                else:
                    print('Livro não encontrado!')

                input('Pressione Enter para continuar...')

            # =========================================

            elif opcao == '3':
                cursor.execute('SELECT * FROM livros')

                Livros = cursor.fetchall()

                print()
                print('=========== LIVROS DISPONÍVEIS ===========')

                for i in range(len(Livros)):

                    print(f'[{i}] {Livros[i]["titulo"]} - R$ {Livros[i]["preco"]:.2f}')
                print()
                while True:
                    indice = input('Digite o índice do livro: ')
                    try:
                        indice = int(indice)
                        break
                    except:
                        print('Digite apenas numeros!')

                if indice < 0 or indice >= len(Livros):
                    print('Índice inválido!')

                else:

                    livro = Livros[indice]

                    preco_livro = float(livro['preco'])

                    if preco_livro > conta:

                        print('Saldo insuficiente!')

                    else:

                        conta -= preco_livro
                        cashback = preco_livro * (cashback_porcentagem / 100)
                        conta += cashback

                        cursor.execute('''
                        INSERT INTO compras (usuario_id, livro_id)
                        VALUES (%s, %s)
                        ''', (usuario_logado['id'], livro['id']))
                        conexao.commit()

                        cursor.execute('''
                        UPDATE usuarios
                        SET saldo = %s
                        WHERE id = %s
                        ''', (conta, usuario_logado['id']))
                        conexao.commit()

                        cursor.execute('''
                        INSERT INTO extrato (usuario_id, descricao)
                        VALUES (%s, %s)
                        ''', (usuario_logado['id'], f'Compra: {livro["titulo"]} - R$ {preco_livro:.2f}'))
                        conexao.commit()

                        cursor.execute('''
                        INSERT INTO extrato (usuario_id, descricao)
                        VALUES (%s, %s)
                        ''', (usuario_logado['id'], f'Cashback recebido: R$ {cashback:.2f}'))
                        conexao.commit()

                        print('Comprando livro...')
                        time.sleep(1)
                        print(f'Livro comprado! Você recebeu R$ {cashback:.2f} de cashback!')

                input('Pressione Enter para continuar...')

            # =========================================

            elif opcao == '4':

                print()
                print('=========== MEUS LIVROS ===========')

                cursor.execute('''
                SELECT livros.titulo
                FROM compras
                INNER JOIN livros
                ON compras.livro_id = livros.id
                WHERE compras.usuario_id = %s
                ''', (usuario_logado['id'],))

                livros = cursor.fetchall()

                if len(livros) == 0:

                    print('Nenhum livro comprado.')

                else:

                    for livro in livros:

                        print(f"- {livro['titulo']}")

                input('Pressione Enter para continuar...')

            # =========================================

            elif opcao == '5':

                valor = float(input('Digite o valor do depósito: '))
                
                if valor <= 0:

                    print('Valor inválido!')

                else:

                    conta += valor


                    cursor.execute('''
                    UPDATE usuarios
                    SET saldo = %s
                    WHERE id = %s
                    ''', (conta, usuario_logado['id']))
                    conexao.commit()

                    cursor.execute('''
                    INSERT INTO extrato (usuario_id, descricao)
                    VALUES (%s, %s)
                    ''', (usuario_logado['id'], f'Depósito: R$ {valor:.2f}'))
                    conexao.commit()


                    print('Depositando...')
                    time.sleep(1)

                    print('Dinheiro adicionado!')

                input('Pressione Enter para continuar...')

            # =========================================

            elif opcao == '6':
                
                
                cursor.execute('''
                SELECT saldo
                FROM usuarios
                WHERE id = %s
                ''', (usuario_logado['id'],))
                saldo = cursor.fetchone()


                print()
                print(f'Saldo atual: R$ {saldo["saldo"]:.2f}')

                input('Pressione Enter para continuar...')

            # =========================================

            elif opcao == '7':

                print()
                print('=========== EXTRATO ===========')
                print()

                cursor.execute(
                    '''
                    SELECT descricao
                    FROM extrato
                    WHERE usuario_id = %s
                    ''',
                    (usuario_logado['id'],)
                )
                movimentacoes = cursor.fetchall()


                if len(movimentacoes) == 0:

                    print('Nenhuma movimentação.')

                else:

                    for item in movimentacoes:

                        print(item['descricao'])

                input('Pressione Enter para continuar...')

            # =========================================

            elif opcao == '8':

                titulo = input('Título: ')
                autor = input('Autor: ')
                descricao = input('Descrição: ')
                genero = input('Gênero: ')

                while True:
                    preco = input('Preço: ')

                    try:
                        preco = float(preco)
                        break
                    except:
                        print('Preço inválido!')

                while True:
                    paginas = input('Páginas: ')

                    try:
                        paginas = int(paginas)
                        break
                    except:
                        print('Número de páginas inválido!')

                try:
                    cursor.execute(
                        '''
                        INSERT INTO livros
                        (titulo, autor, descricao, genero, preco, paginas)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        ''', (titulo, autor, descricao, genero, preco, paginas)
                    )

                    conexao.commit()

                    print()
                    print('Livro adicionado!')
                except Exception as erro:
                    print('Erro ao adicionar livro!')
                    print(erro)

                input('Pressione Enter para continuar...')
            # =========================================

            elif opcao == '9':

                buscar = input('Digite o título do livro: ')

                cursor.execute(
                    '''
                    SELECT * FROM livros
                    WHERE LOWER(titulo) = LOWER(%s)
                    ''',
                    (buscar,)
                )

                livro = cursor.fetchone()

                if livro:

                    titulo = input('Novo título: ')
                    autor = input('Novo autor: ')
                    descricao = input('Nova descrição: ')
                    genero = input('Novo gênero: ')

                    while True:
                        preco = input('Novo preço: ')

                        try:
                            preco = float(preco)
                            break
                        except:
                            print('Preço inválido!')

                    while True:
                        paginas = input('Novas páginas: ')

                        try:
                            paginas = int(paginas)
                            break
                        except:
                            print('Número de páginas inválido!')

                    try:
                        cursor.execute(
                            '''
                            UPDATE livros
                            SET titulo = %s, autor = %s,
                            descricao = %s, genero = %s,
                            preco = %s, paginas = %s
                            WHERE id = %s
                            ''',
                            (
                            titulo, autor,
                            descricao, genero,
                            preco, paginas,
                            livro['id']
                            )
                        )

                        conexao.commit()

                        print('Livro atualizado!')

                    except Exception as erro:

                        print('Erro ao atualizar livro!')
                        print(erro)

                else:

                    print('Livro não encontrado!')

                input('Pressione Enter para continuar...')

            # =========================================

            elif opcao == '10':


                buscar = input('Digite o título do livro: ')

                cursor.execute(
                    '''
                    SELECT * FROM livros
                    WHERE LOWER(titulo) = LOWER(%s)
                    ''',
                    (buscar,)
                )

                livro = cursor.fetchone()

                if livro:

                    try:
                        cursor.execute(
                            '''
                            DELETE FROM livros
                            WHERE id = %s
                            ''', (livro['id'],))
                        conexao.commit()

                        print('Livro removido!')

                    except Exception as erro:
                        print('Erro ao remover livro!')
                        print(erro)

                else:
                    print('Livro não encontrado!')

                input('Pressione Enter para continuar...')

            # =========================================

            elif opcao == '11':

                novo_nome = input('Novo nome: ')
                nova_senha = input('Nova senha: ')

                cursor.execute(
                    '''
                    UPDATE usuarios
                    SET nome = %s, senha = %s
                    WHERE id = %s
                    ''', (novo_nome, nova_senha, usuario_logado['id']))

                conexao.commit()
                print('Conta atualizada!')
            
            # =========================================

            elif opcao == '12':

                confirmar = input('Digite sua senha para confirmar: ')

                if confirmar == usuario_logado['senha']:

                    cursor.execute(
                        '''
                        DELETE FROM compras
                        WHERE usuario_id = %s
                        ''', (usuario_logado['id'],))
                    conexao.commit()

                    cursor.execute(
                        '''
                        DELETE FROM extrato
                        WHERE usuario_id = %s
                        ''', (usuario_logado['id'],))
                    conexao.commit()

                    cursor.execute(
                        '''
                        DELETE FROM usuarios
                        WHERE id = %s
                        ''',
                        (usuario_logado['id'],)
                    )

                    conexao.commit()

                    print('Conta excluída!')
                    break

                else:
                    print('Senha incorreta!')

            # =========================================

            elif opcao == '0':

                print()
                print('Saindo da Pointbook...')
                fechar_conexao(conexao)
                time.sleep(1)

            else:
                print('Opção inválida!')

    else:
        print('Usuário ou senha incorretos')

# =========================================

def cadastrar():

    janela_cadastro = tk.Toplevel()

    janela_cadastro.title('Cadastro')

    tk.Label(janela_cadastro, text='Novo usuário').pack()

    novo_usuario = tk.Entry(janela_cadastro)
    novo_usuario.pack()

    tk.Label(janela_cadastro, text='Nova senha').pack()

    nova_senha = tk.Entry(janela_cadastro, show='*')
    nova_senha.pack()

    def salvar_usuario():

        nome = novo_usuario.get()
        senha = nova_senha.get()

        if nome == '' or senha == '':

            print('Preencha todos os campos!')
            return

        try:

            cursor.execute(
                '''
                INSERT INTO usuarios
                (nome, senha, saldo)
                VALUES (%s, %s, %s)
                ''', (nome, senha, 0)
            )

            conexao.commit()

            print('Usuário cadastrado!')

            janela_cadastro.destroy()

        except Exception as erro:

            print('Erro ao cadastrar usuário!')
            print(erro)

    tk.Button(
        janela_cadastro,
        text='Cadastrar',
        command=salvar_usuario
    ).pack()

janela = tk.Tk()

janela.title('Pointbook')

tk.Label(janela, text='Usuário').pack()

usuario = tk.Entry(janela)
usuario.pack()

tk.Label(janela, text='Senha').pack()

senha = tk.Entry(janela, show='*')
senha.pack()

tk.Button(janela, text='Entrar', command=login).pack()
tk.Button(janela, text='Cadastrar', command=cadastrar).pack()
janela.mainloop()