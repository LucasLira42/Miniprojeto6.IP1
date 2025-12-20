
import interface

from indices import taxa_mensal_rendimento
from indices import gastos


def carregar_dados_pessoas(pessoas, endereço_arquivo):
    pessoas = []

    pasta, nome, extensão_arquivo = endereço_arquivo.split(";")

    with open (f"{pasta}\{nome}.{extensão_arquivo}","r", encoding ="utf-8") as arquivo:
        linhas = arquivo.readlines()

        for linha in linhas:
         nome, patrimonio, salario = linha.split(",")
         
         interface.inserir_pessoa(pessoas,nome,salario,patrimonio)
         return nome, salario, patrimonio

def salvar_dados_pessoas(pessoas, endereço_arquivo):
    dados = input("digite separado por ' ; ' o nome, o salário e o patrimonio")
    nome, salario, patrimonio = dados.split(";")
    with open (f"endereço_arquivo","a", encoding ="utf-8") as arquivo:
        arquivo.write(f'{nome} , {salario} , {patrimonio}\n')
        


def mostrar_dados_pessoa(pessoa):
    print(f"{pessoa.nome:<20}, salário {pessoa.salario:<10.2f}, patrimonio: {pessoa.patrimonio:<13.2f} ")

def mostrar_dados_pessoas(pessoas):
    for i in pessoas: mostrar_dados_pessoa(i)

