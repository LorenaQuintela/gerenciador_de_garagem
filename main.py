# Crud de carros -> Gerenciador de Garagem que permita cadastrar, listar, editar, deletar e sair.
import json
from tabulate import tabulate

def ler_carros_arquivo():
  try:
    with open("carros.json", "r") as arquivo_json:
        lista_convertida = json.load(arquivo_json)
        return lista_convertida
  except FileNotFoundError:
    print("Primeira execução. Arquivo vazio.")

    # Na primeira execução se o programa não achar o arquivo, ele cria uma lista vazia e retorna ela. 
    lista_convertida = []
    return lista_convertida
  
  except json.decoder.JSONDecodeError:
    print("Conteúdo do arquivo não pode ser convertido.")

    lista_convertida = []
    return lista_convertida
  
def salvar_carro(lista_carros):
  with open("carros.json", "w") as arquivo_json:
    json.dump(lista_carros, arquivo_json, indent=2)

 

def encontrar_carro(placa, lista_carros):
  carro_encontrado = None

  for carro in lista_carros:
    if carro["placa"].lower() == placa.lower():
      carro_encontrado = carro
      break
  return carro_encontrado

def cadastrar_carro(placa, cor, modelo, ano):
  carro = {
    "placa": placa,
    "cor": cor,
    "modelo": modelo,
    "ano": ano
  }

  lista_carros = ler_carros_arquivo()
  lista_carros.append(carro)
  salvar_carro(lista_carros)
  print("\nCarro cadastrado com sucesso!")

def exibir_carros_lista():
  lista_carros = ler_carros_arquivo()

  if len(lista_carros) == 0:
    print("\nNenhum carro cadastrado.")
    return
  
  print("\n---------------------- LISTA DE CARROS ------------------------")
  
  for carro in lista_carros:
    print(f"Placa: {carro["placa"]} | Modelo: {carro["modelo"]} | Cor: {carro["cor"]} | Ano: {carro["ano"]}")

  print(63*"-")
def exibir_carros_tabelas():
  lista_carros = ler_carros_arquivo()

  if len(lista_carros) ==0:
    print("\nNenhum carro cadastrado.")
    return

  print("------------ Tabela de Carros ------------")

  tabela = tabulate(lista_carros, headers="keys", tablefmt="fancy_grid")
  print(tabela)

def editar_carro(placa_busca, nova_placa, nova_cor, novo_modelo, novo_ano):
  lista_carros = ler_carros_arquivo()
  carro_existente = encontrar_carro(placa_busca, lista_carros)

  dicionario_atualizacao = {
    "placa": carro_existente["placa"],
    "cor": carro_existente["cor"],
    "modelo": carro_existente["modelo"],
    "ano": carro_existente["ano"]
  }

  if len(nova_placa) > 0:  
    dicionario_atualizacao["placa"] = nova_placa

  if len(nova_cor) > 0:
    dicionario_atualizacao["cor"] = nova_cor

  if len(novo_modelo) > 0:
    dicionario_atualizacao["modelo"] = novo_modelo

  if novo_ano: #Só será True se vier um inteiro válido nesse novo ano.
    dicionario_atualizacao["ano"] = (novo_ano)
    
  carro_existente["placa"] = dicionario_atualizacao["placa"]
  carro_existente["cor"] = dicionario_atualizacao["cor"]
  carro_existente["modelo"] = dicionario_atualizacao["modelo"]
  carro_existente["ano"] = dicionario_atualizacao["ano"]

  salvar_carro(lista_carros)

  print("\nCarro editado com êxito.")

#Precisa referenciar uma informação única no caso (Placa)
def deletar_carro(carro_apagado):
  lista_carros = ler_carros_arquivo()

  lista_carros.remove(carro_apagado)
  salvar_carro(lista_carros)

  print("\nCarro removido com sucesso!")
    
def exibir_menu():
  print("\n--- GERENCIADOR DE GARAGEM ---\n")
  print("1 - Cadastrar um carro")
  print("2 - Exibir os carros existentes(lista).")
  print("3 - Exibir os carros existentes(tabela).")
  print("4 - Editar um carro")
  print("5 - Deletar um carro")
  print("6 - Sair")

while True:
  exibir_menu()

  opcao = input("Escolha uma opção: ").strip()
  print(f"A opção escolhida foi {repr(opcao)}")

  if opcao == "1":
    placa = input("Digite a placa: ").strip()
    if len(placa) == 0:
      print("\nO campo placa não pode ser vazio.")
      continue
    
    lista_carros = ler_carros_arquivo()
    carro_existente = encontrar_carro(placa, lista_carros)
    if carro_existente != None:
      print("\nJá existe um carro cadastrado com essa placa.")
      continue
      
    cor = input("Digite a cor: ").strip()
    if len(cor) == 0:
      print("\nO campo cor não pode ser vazio.")
      continue
    
    modelo = input("Digite o modelo: ").strip()
    if len(modelo) == 0:
      print("\nO campo modelo não pode ser vazio.")
      continue
      
    try:
      ano = int(input("Digite o ano: "))
    except ValueError:
      print("Ano inválido. Digite apenas números.")
      continue

    cadastrar_carro(placa, cor, modelo, ano)
  elif opcao == "2":
    exibir_carros_lista()
  elif opcao == "3":
    exibir_carros_tabelas()
  elif opcao == "4":
    placa_busca = input("Digite a placa do carro que deseja atualizar: ").strip()

    lista_carros = ler_carros_arquivo()
    carro_existente = encontrar_carro(placa_busca, lista_carros)
    
    if carro_existente == None:
      print("\nNão foi encontrado o carro com essa placa!")
      continue

    print("\nPressione Enter para manter o valor atual.")
    
    nova_placa = input(f"Nova placa (atual:{carro_existente["placa"]}): ").strip()
    if len(nova_placa) > 0 and (nova_placa.lower() != carro_existente["placa"].lower()):
      if encontrar_carro(nova_placa, lista_carros) != None:
        print("Já existe um outro com essa placa.")
        continue

    nova_cor = input(f"Nova cor (atual: {carro_existente["cor"]}): ").strip()
    novo_modelo = input(f"Novo modelo (atual: {carro_existente["modelo"]}): ").strip()

    novo_ano = input(f"Novo ano (atual: {carro_existente["ano"]}): ")

    if len(novo_ano) > 0:
      try:
        novo_ano = int(novo_ano) #Pega o ano em formato de string e converte para inteiro
      except ValueError:
        print("Ano inválido. Alterações ignoradas.")
        continue

    editar_carro(placa_busca, nova_placa, nova_cor, novo_modelo, novo_ano)
  elif opcao == "5":
    placa = input("Digite a placa do carro a ser deletado: ").strip()
    lista_carros = ler_carros_arquivo()
    carro_retornado = encontrar_carro(placa, lista_carros)
    
    if carro_retornado == None:
      print("\nNão foi encontrado o carro com essa placa!")
      continue
    deletar_carro(carro_retornado)
  elif opcao == "6":
    print("\nEncerrando o Gerenciador de Garagem! Até mais.")
    break
  else:
    print("\nOpção inválida!!")
