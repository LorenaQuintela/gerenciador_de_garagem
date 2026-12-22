# Módulo com as funções de serviço, como: ler carros no arquivo, salvar e encontrar.
from dao.carros_dao import ler_carros_arquivo, salvar_carro
from utils.carros_utils import encontrar_carro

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

def editar_carro (placa_busca, nova_placa, nova_cor, novo_modelo, novo_ano):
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