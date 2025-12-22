
from pessoa import Pessoa
import interface 
import simulador 
import dados 
import indices 
def main(): 
 pessoas = [] 
 opcao = False
 while opcao == False:   

        print(f"[C]arregar dados das pessoas")
        print(f"s[A]lvar dados das pessoas")        
        print(f"[D]igitar dados de nova pessoa")
        print(f"[M]ostar pessoas cadastradas")
        print(f"s[I]mular um mes das financas atualizadas das pessoas depois de mostrar")
        print(f"[S]air")
        opcao = input("")

        if opcao == "C" or opcao =="c":
            pessoas = []
            dados.carregar_dados_pessoas(pessoas,"rsc\pessoas.txt")
            opcao = False
        
        elif opcao == "A" or opcao =="a":
            dados.salvar_dados_pessoas("rsc\pessoas.txt")
            print("sempre que adicionar uma pessoa, clique seguidamente em carregar dados para que possa ser exibido seus dados em 'mostrar dados'")
            opcao = False

        elif opcao == "D" or opcao == "d":
            dados.digitar_dados_pessoa(pessoas)
            opcao = False
            
        elif opcao == "M" or opcao == "m":
            if pessoas:
                interface.mostrar_dados_pessoas(pessoas)
            else:
                print("Não há nada para mostrar aqui")
            opcao = False
            
        elif opcao == "I" or opcao =="i":
            simulador.simular_mes_populacao(pessoas,indices.taxa_mensal_rendimento,indices.gastos)
            opcao = False
    
        elif opcao == "S" or opcao =="s":
            opcao = True
            print("encerrando...")
            break
        
        else:
            opcao = False
            
if __name__ == "__main__":
        main()




    