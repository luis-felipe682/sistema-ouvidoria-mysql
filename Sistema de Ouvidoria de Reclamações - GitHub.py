# CURSO: INTELIGÊNCIA ARTIFICIAL | LUIS FELIPE BORGES VIANA | RA: 2615110031
# 2ª ENTREGA: Sistema de Ouvidoria de Reclamações com persistência em MySQL

from operacoesbd import criarConexao, encerrarConexao, insertNoBancoDados, listarBancoDados, atualizarBancoDados, excluirBancoDados

# Abre a conexão com o banco (ajuste usuário/senha/banco conforme o seu MySQL)
conexao = criarConexao("localhost", "root", "SUA_SENHA_AQUI", "ouvidoria")

while True:
    print("\n1) Listar \n2) Registrar \n3) Quantidade \n4) Pesquisar \n5) Remover \n6) Atualizar \n7) Sair")
    opcao = int(input("Digite a sua opção: "))

    if opcao == 1:
        sql = "SELECT id, texto FROM reclamacoes"
        resultados = listarBancoDados(conexao, sql)
        if len(resultados) > 0:
            print("Lista de Reclamações")
            for item in resultados:
                print(f"- [{item[0]}] {item[1]}")
        else:
            print("Não temos reclamações a serem exibidas.")

    elif opcao == 2:
        nova_reclamacao = input("Digite a sua reclamação: ")
        sql = "INSERT INTO reclamacoes (texto) VALUES (%s)"
        insertNoBancoDados(conexao, sql, (nova_reclamacao,))
        print("Reclamação registrada com sucesso!")

    elif opcao == 3:
        sql = "SELECT COUNT(*) FROM reclamacoes"
        resultado = listarBancoDados(conexao, sql)
        print("Atualmente tem(os)", resultado[0][0], "reclamação(ões)")

    elif opcao == 4:
        posicao = int(input("Digite o ID da reclamação: "))
        sql = "SELECT texto FROM reclamacoes WHERE id = %s"
        resultado = listarBancoDados(conexao, sql, (posicao,))
        if resultado:
            print("A reclamação buscada é", resultado[0][0])
        else:
            print("Posição informada é inválida!")

    elif opcao == 5:
        posicao = int(input("Digite o ID da reclamação a ser removida: "))
        sql = "DELETE FROM reclamacoes WHERE id = %s"
        linhas = excluirBancoDados(conexao, sql, (posicao,))
        if linhas > 0:
            print("Reclamação removida com sucesso!")
        else:
            print("Posição informada é inválida!")

    elif opcao == 6:
        posicao = int(input("Digite o ID da reclamação a ser atualizada: "))
        nova_reclamacao = input("Digite o novo texto da reclamação: ")
        sql = "UPDATE reclamacoes SET texto = %s WHERE id = %s"
        linhas = atualizarBancoDados(conexao, sql, (nova_reclamacao, posicao))
        if linhas > 0:
            print("Reclamação atualizada com sucesso!")
        else:
            print("Posição informada é inválida!")

    elif opcao == 7:
        encerrarConexao(conexao)
        break

    else:
        print("Opção Inválida")

print("Obrigado!")