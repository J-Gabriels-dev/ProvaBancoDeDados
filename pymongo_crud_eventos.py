# Arquivo para os estudantes preencherem as lacunas
# Preencha os espaços em branco (______) com o código correto para interagir com o MongoDB

# LACUNA 1: Importe a função get_database do arquivo pymongo_get_connection_eventos
from pymongo_get_connection_eventos import get_database

def main():
    # 1. Obtendo a conexão com o banco de dados
    dbname = get_database()
    if dbname is None:
        print("Não foi possível conectar ao banco de dados. Encerrando.")
        return

    # 2. Selecionando a coleção 'participantes'
    # LACUNA 2: Nome da coleção
    colecao = dbname["participantes"]

    print("\n--- 1. INSERÇÃO (Create) ---")
    # LACUNA 3: Crie a estrutura do documento a ser inserido, inclua pelo menos 4 campos
    def inserirAluno():
    # Inserindo um único documento
    # Dica: Qual método usamos para inserir apenas UM documento?
        colecao.insert_one(
            {
             "_id": "g11",
             "nome":"Gabriel",
             "idade": 18
             }
        )  # LACUNA 4: Método de inserção
        print("Participante inserido com sucesso!")
    
    #print("\n--- 2. CONSULTA (Read) ---")
    # Buscando o participante recém-inserido pelo ID
    # LACUNA 5: Crie um filtro de busca para a coleção que você selecionou
    filtro_busca = (
            {
                "_id": "g11"
            }
    )

    def buscarPorId():
        print(colecao.find(filtro_busca))
    
    buscarPorid()
    
    # Dica: Qual método usamos para buscar apenas UM documento?
    # LACUNA 5: Método de busca
    participante_encontrado = colecao.find_one() 
    print(f"Participante encontrado: {participante_encontrado}")

    #print("\n--- 3. ATUALIZAÇÃO (Update) ---")
    # LACUNA 6: Crie um filtro para atualização
    
    # LACUNA 7: Monte a estrutura de atualização
    def atualizar():
        filtro_update = ({"_id": "g11"})
        novos_valores = {"$set":{"nome": "João","idade": 19}} 
        # LACUNA 8: Teste a atualização
        colecao.update_one(filtro_update,novos_valores)
        print("Participante atualizado com sucesso!")
    #atualizar()
    #print("\n--- 4. EXCLUSÃO (Delete) ---")
    # Excluindo o participante de teste
    # LACUNA 9: Crie um filtro para exclusão

    def deletar():
        filtro_delete = {"_id":"g11"}
    # Dica: Qual método usamos para excluir apenas UM documento?
    # LACUNA 6: Método de exclusão
        colecao.delete_one(filtro_delete)
        print("Participante excluído com sucesso!")
    deletar()
    #print("\n--- 5. CONSULTA AVANÇADA ---")
    # Crie uma consulta utilizando agregação ou operadores de comparação
    # Faça um comentário, indocando o que a consulta faz, exemplo: Listando os participantes em ordem alfabética
    

if __name__ == "__main__":
    main()
