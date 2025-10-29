
import json
import os
DB_PATH = "timbres.json"

#Configurações de banco de dados
def read_db():
    #Essa função conecta no pseudo bando de dados
    #Verifica se o arquivo existe, caso não exista ele cria o arquivo e retorna um array vazio
    #Caso não consiga conectar retorna um erro
    try:
        if not os.path.exists(DB_PATH):
            with open(DB_PATH, 'w') as f:
                json.dump([],f)
        with open(DB_PATH, 'r') as f:
            if os.stat(DB_PATH).st_size == 0:
                return []
            return json.load(f)
    except Exception as e:
        print("Não foi possivel conectar ao banco de dados. ERROR: {e}")
        return


def write_db(data):
    #Essa função escreve no banco de dados,
    #Concede as permissão de escrita no arquivo, e formata, caso não consiga escrever exibe um erro na tela
    try:
        with open(DB_PATH, 'w') as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print("Não foi possivel conectar ao banco de dados. ERROR: {e}")
        return

#Operações no banco de dados
def getTimbreById(id):
    #essa função pega todos os registros do banco
    #intera sobre os registros do banco e retorna o id selecionado
    data= read_db()
    timbre = None
    for t in data:
        if t["id"] == id:
            timbre = t
            break
    return timbre

def getAllTimbres():
    #essa função retorna todos os registros do banco
    return read_db()

def createTimbre(timbre):
    #essa função cria um novo registro no banco de dados
    #conecta ao banco de dados em modo escrita
    # define um id com base no ultimo registro do banco
    #adiciona o id no final do documento e escreve no banco 
    data = read_db()
    id =len(data)
    timbre["id"] = id
    data.append(timbre)
    write_db(data)
    return True


def updateTimbre(id, timbre):
    #essa função atualiza um registro do banco de dados
    #conecta ao banco de dados em modo escrita
    #busca o id que deseja atualizar
    #se nao encontrar retorna false
    #busca todos o registros no banco e atuliza o registro do banco com base no id atualizando os dados
    #escreve o novo registro no banco
    data = read_db()
    if getTimbreById(id) is None:
        return False
    for i in range(len(data)):
        if data[i]["id"] == id:
            data[i] = timbre
            data[i]["id"] = id
            print(data[i])
            break
    write_db(data)
    return True

def deleteTimbre(id):
    #essa função conecta ao banco em modo leitura, busca por um id no banco e remove esse registro
    data = read_db()
    if getTimbreById(id) is None:
        return False
    data.remove(getTimbreById(id))
    write_db(data)
    return True

#funções de menu
def getAllTimbresMenu():
    #função responsavel por gerenciar o menu de criação
    #retorna todos os registros do banco formatando a saida
    print("** BUSCAR TODOS OS TIMBRES **")
    data = getAllTimbres()
    print(json.dumps(data, indent=4, ensure_ascii=False))



def getTimbreByIdMenu():
    #função responsavel por gerenciar o menu de criação
    #busca por um registro no banco e retorna com base em seu id
    #caso nao encontre retorna uma mensagem de erro
    #formata a saida e exibe na tela
    print("** BUSCAR TIMBRE POR ID **")
    id = int(input("Digite o número do id do timbre: "))
    timbre = getTimbreById(id)
    if timbre is None:
        print("Timbre não encontrado")
        return
    timbre = getTimbreById(id)
    print(json.dumps(timbre, indent=4, ensure_ascii=False))

def inputTimbreFactory() :
    #função responsavel por criar construir o arquivo que sera salvo no caso de atualização e criação
    #retorna o objeto criado
    musica = input("Digite a música: ")
    guitarra = input("Digite a guitarra: ")
    ganho = input("Digite o ganho: ")
    graves = input("Digite os graves: ")
    agudos = input("Digite os agudos: ")
    medios = input("Digite os medios: ")
    timbre = {'musica': musica.lower().strip(), 'guitarra': guitarra.lower().strip(), 'ganho': ganho, 'graves':graves, "medios": medios, 'agudos': agudos}
    return timbre


def createTimbreMenu():
    #função responsavel por controlar o menu de criação
    #chama o factory para criaçao do objeto
    #cria o timbre e salva no banco
    #escreve na tela uma mensagem
    print("** CRIAR TIMBRE **")
    timbre = inputTimbreFactory()
   
    createTimbre(timbre)
    print("Timbre criado com sucesso!")

def updateTimbreMenu():
    #função responsavel por controlar o menu de atualização
    #solicita o id para atualização
    #chama a factory que ira criar o objeto
    #tenta buscar no banco pelo id, caso nao encontre retorna mensagem de erro
    #caso encontre retorna mensagem de sucesso
    print("** ATUALIZAR TIMBRE **")
    id = int(input("Digite o id do timbre que deseja atualizar: ").isdigit())
    timbre = inputTimbreFactory()
    if(updateTimbre(id, timbre) == False):
        print("Timbre não encontrado") 
        return
    print("Timbre atualizado com sucesso!")

def deleteTimbreMenu():
    #função responsavel por controlar o menu de deleção
    #solicita um id, caso não encontre correspondencia no banco retorna mensagem de erro
    #caso encontre retorna mensagem de sucesso
    print("** DELETAR TIMBRE **")
    id = int(input("Digite o id do timbre que deseja deletar: "))
    if(deleteTimbre(id) == False):
        print("Timbre não encontrado") 
        return
    print("Timbre deletado com sucesso!")



def menu():
    #função responsavel por gerenciar o menu
    #solicita um numero apra acessar o menu
    #chama a função correspondente ao menu solicitado
    print("\n")
    print("\n")
    print("** MENU **")
    print("1 - buscar todos os timbres")
    print("2 - buscar timbre por id")
    print("3 - criar timbre")
    print("4 - atualizar timbre")
    print("5 - deletar timbre")
    print("0 - sair")
    option = int(input("Digite a opção desejada: "))
    
    match option:
        case 1:
            getAllTimbresMenu()
            menu()
        case 2:
            getTimbreByIdMenu()
            menu()
        case 3:
            createTimbreMenu()
            menu()
        case 4:
            updateTimbreMenu()
            menu()
        case 5:
            deleteTimbreMenu()
            menu()
        case 0:
            print("Saindo...")
            exit()
        case _:
            print("Opção inválida... tente novamente")
            menu()


if __name__ == "__main__":
    #função main que chama as outras funções
    menu()


