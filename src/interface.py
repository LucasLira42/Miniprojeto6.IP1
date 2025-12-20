from pessoa import Pessoa
from indices import taxa_mensal_rendimento
from indices import gastos


def inserir_pessoa(pessoas,nome,salario,patrimonio):  
    nova_pessoa = Pessoa(nome,salario,patrimonio,0)
    pessoas.append(nova_pessoa)
    

def digitar_dados_pessoa(pessoas):
    nome = input("digite aqui seu nome: ")
    salario = float(input("digite aqui o seu salário: "))
    patrimonio = float(input("digite aqui o seu patrimônio: "))

    inserir_pessoa(pessoas,nome,salario,patrimonio)
