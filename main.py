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
