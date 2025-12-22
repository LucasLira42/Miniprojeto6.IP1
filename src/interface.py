from pessoa import Pessoa
from indices import taxa_mensal_rendimento
from indices import gastos
import dados



def digitar_dados_pessoa(pessoas):
    nome = input("digite aqui seu nome: ")
    salario = float(input("digite aqui o seu salário: "))
    patrimonio = float(input("digite aqui o seu patrimônio: "))

    dados.inserir_pessoa(pessoas,nome,salario,patrimonio)

def mostrar_dados_pessoa(pessoa):
    print(f"{pessoa.nome:<20}, salário {pessoa.salario:<10.2f}, patrimonio: {pessoa.patrimonio:<13.2f} ")

def mostrar_dados_pessoas(pessoas):
    for i in pessoas: mostrar_dados_pessoa(i)

