#Mercado do Jonas

# Cadasrro de produtos, precisa ter tres funcões, cadastrar, listar e encerrar.

produtos=[]

def cadastrar_produtos():
  nome = input("Nome do produto: ");
  quantidade = input("Quantidade: ")
  preco = input("preco: ")
  
  produto = {
  "nome":(nome),
  "quantidade": (quantidade),
  "preco": (preco)
  }

  produtos.append(produto)

  print("Nome:",produto["nome"])
  print("Quantidade:",produto["quantidade"])
  print("Preço:",produto["preco"])
  print("Produto cadastrado com sucesso!")
  
def listar_produtos():
  print("\nProdutos cadastrados:")
  for produto in produtos:
    print ("---------------")
    
    print("Nome:",produto["nome"])
    print("Quantidade:",produto["quantidade"])
    print("Preço:",produto["preco"])
    
  print("Total de produtos:", len(produtos))

def pesquisar_produtos():
  nome = input("Digite o nome do produto: ")
  encontrou = False
  for produto in produtos:
    if nome == produto["nome"]:
      print("Produto encontrado:")
      print("Nome:", produto["nome"])
      print("Quantidade:", produto["quantidade"])
      print("Preço:", produto["preco"])
      encontrou = True
      break
  if not encontrou:
    print("Produto não cadastrado.")

def editar_produto():
  nome = input("Digite o nome do produto: ")
  
  encontrou = False
  
  for produto in produtos:
    if nome == produto["nome"]:
      print("Produto encontrado:")
      print("Nome:", produto["nome"])
      print("Quantidade:", produto["quantidade"])
      print("Preço:", produto["preco"])
      
      encontrou = True
      
      novo_nome = input("Editar nome: ")
      produto["nome"] = novo_nome
      
      nova_quantidade = input("Editar quantidade: ")
      produto["quantidade"] = nova_quantidade
      
      novo_preco = input("Editar preço: ")
      produto["preco"] = novo_preco
      
      print("Protudo atualizado com sucesso!")
      break
    
  if not encontrou:
    print("Produto não cadastrado.")
  
def remover_produto():
    nome = input("Digite o nome do produto: ")

    encontrou = False

    for produto in produtos:
        if nome == produto["nome"]:
          print("Produto encontrado:")
          print("Nome:", produto["nome"])
          print("Quantidade:", produto["quantidade"])
          print("Preço:", produto["preco"])
          
          encontrou = True

        confirmacao = input("Deseja remover? (s/n): ")
          
        if confirmacao == "s":
          produtos.remove(produto)
          print("Produto removido com sucesso!")
            
          break

    if not encontrou:
      print("Produto não cadastrado.")

def encerrar():
  print("Sistema Encerrado.")

rodando = True

while rodando:
  print("===== MERCADO DO JONAS =====")
  print("1 - Cadastrar produto")
  print("2 - Listar produtos")
  print("3 - Pesquisar produtos")
  print("4 - Editar produto")
  print("5 - Remover Produto")
  print("6 - Encerrar")
  
  opcao=input("Escolha uma opção:")
  
  if opcao == "1":
    cadastrar_produtos()

  elif opcao == "2":
    listar_produtos()
  
  elif opcao == "3":
    pesquisar_produtos()
    
  elif opcao == "4":
    editar_produto()
    
  elif opcao == "5":
    remover_produto()
  
  elif opcao == "6":
    encerrar()
    rodando = False