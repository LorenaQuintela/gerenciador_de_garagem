# Crud de carros -> Gerenciador de Garagem que permita cadastrar, listar, editar, deletar e sair.

from interfaces.cli import exibir_carros_lista, exibir_carros_tabelas, exibir_menu, entrada_cadastrar_carro, entrada_editar_carro, entrada_deletar_carro

while True:
  exibir_menu()

  opcao = input("Escolha uma opção: ").strip()
  print(f"A opção escolhida foi {repr(opcao)}")

  if opcao == "1":
    entrada_cadastrar_carro()
  elif opcao == "2":
    exibir_carros_lista()
  elif opcao == "3":
    exibir_carros_tabelas()
  elif opcao == "4":
    entrada_editar_carro()
  elif opcao == "5":
    entrada_deletar_carro()
  elif opcao == "6":
    print("\nEncerrando o Gerenciador de Garagem! Até mais.")
    break
  else:
    print("\nOpção inválida!!")
