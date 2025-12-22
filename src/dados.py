
import interface

from indices import taxa_mensal_rendimento
from indices import gastos
from pessoa import Pessoa


def carregar_dados_pessoas(pessoas, endereço_arquivo):

    #pasta, nome, extensão_arquivo = endereço_arquivo.split(";")

    with open (f"{endereço_arquivo}","r", encoding ="utf-8") as arquivo:
        linhas = arquivo.readlines()
        for linha in linhas:
            nome, salario, patrimonio = linha.strip().split(",")
            salario = float(salario)
            patrimonio = float(patrimonio)
            inserir_pessoa(pessoas,nome,salario,patrimonio)
    

def salvar_dados_pessoas(endereço_arquivo):
    dados = input("digite separado por ' , ' o nome, o salário e o patrimonio: ")
    nome, salario, patrimonio = dados.split(",")
    with open (f"{endereço_arquivo}","a", encoding ="utf-8") as arquivo:
        arquivo.write(f'\n{nome} , {salario} , {patrimonio}')

        #Não to utilizando a lista

def inserir_pessoa(pessoas,nome,salario,patrimonio):  
    nova_pessoa = Pessoa(nome,salario,patrimonio,0)
    pessoas.append(nova_pessoa)
    