import sqlite3

conn = sqlite3.connect("clientes.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    idade INTEGER,
    cidade Text
)    
""")


clientes = []

while True:
    print("\n1 - Adicionar cliente")
    print("2 - Listar clientes")
    print("3 - Analisar dados")
    print("4 - Buscar cliente")
    print("5 - Deletar cliente")
    print("6 - Atualizar cliente")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        cidade = input("Cidade: ")

        cursor.execute("INSERT INTO clientes (nome, idade, cidade) VALUES (?, ?, ?)", (nome, idade, cidade))
        conn.commit()
        print("Cliente cadastrado!")

    elif opcao == "2":
        cursor.execute("SELECT * FROM clientes")
        clientes = cursor.fetchall()

        if len(clientes) == 0:
            print("Nenhum cliente cadastrado.")
        else:
            for c in clientes:
                print(c)

    elif opcao == "3":
        cursor.execute("SELECT * FROM clientes")
        dados = cursor.fetchall()

        if len(clientes) == 0:
            print("Sem dados!")
        else:
            idades = [c[0] for c in dados]
            print("Média:", sum(idades) / len(idades))
            print("Maior idade:", max(idades))
            print("Menor idade:", min(idades))

    elif opcao == "4":
        nome_busca = input("Digite o nome: ")

        cursor.execute(
            "SELECT * FROM clientes WHERE nome LIKE ?",
            ("%" + nome_busca + "%",)
        )

        resultados = cursor.fetchall()

        if len(resultados) == 0:
            print("Cliente não encontrado.")
        else: 
            for c in resultados:
                print(c)

    elif opcao == "5":
        id_cliente = input("Digite o ID do cliente: ")
        cursor.execute(
            "DELETE FROM clientes WHERE id = ?",
            (id_cliente,)
        )

        conn.commit()

        print("Cliente removido com sucesso!")
    
    elif opcao == "6":
        id_cliente = input("Digite o ID do cliente: ")

        nome = input("Novo nome: ")
        idade = int(input("Nova idade: "))
        cidade = input("Nova cidade: ")

        cursor.execute (
            "UPDATE clientes SET nome = ?, idade = ?, cidade = ? WHERE id = ?",
            (nome, idade, cidade, id_cliente)
        )
        conn.commit()
        print("Cliente atualizado com sucesso!")

    elif opcao == "0":
        print("Encerrando...")
        break
    else:
        print("Opção inválida!")
conn.close()