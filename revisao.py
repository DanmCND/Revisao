
import os

def limpar_tela():
    os.system('cls')

#exc-1.1 = mostrar valor da variavel "nome"
limpar_tela()
nome = str(input("Digite o nome: "))
print(f"Ola {nome}\n")

#________________________________________________________________________

#exec-2.3 = mostrar valor da variavel "senha", e se é igual a "1234" ou não
while True:
    senha = str(input("Digite a senha: "))
    senhas_salvas = ["1234", "5678", "abcd", "senac123", "admin123"]
    if senha in senhas_salvas:
        print("Acesso permitido")
        break
    else:
        print("Acesso negado") 
        os.system('pause')

#________________________________________________________________________

#exc-1.2/exc-2.2 = mostrar valor da variavel "idade", e se é menor ou maior de idade

idade = int(input("Digite a idade: "))
if idade >= 18:
    print(f"Maior de idade, O {nome} tem {idade} anos\n")
else:
    print(f"Menor de idade, O {nome} tem {idade} anos\n")

#________________________________________________________________________

#exec-1.3 = mostrar valor da variavel "cidade"

cidade = str(input("Digite a cidade onde mora: "))
print(f"{nome} mora em {cidade}\n")


#________________________________________________________________________

#exec-1.4/exec-2.1/exec-2.4 = mostrar valor da variavel "numero", e se é par ou impar, e se é maior ou menor que 10

numero = int(input("Digite um número: "))
if numero > 10:
    print(f"O numero {numero} é maior que 10")
else:
    print(f"O numero {numero} é menor ou igual a 10")

if numero % 2 == 0:
    print(f"O numero {numero} é par\n")
else:
    print(f"O numero {numero} é impar\n")

#________________________________________________________________________


#exec-2.5 = mostrar valor da variavel "nota", e se é aprovado ou reprovado

nota = float(input("Digite a nota: "))
if nota >= 7:
    print(f"Nota {nota} - Aprovado\n")
else:
    print(f"Nota {nota} - Reprovado\n")
#________________________________________________________________________

#exc-1.5 = mostrar valor da variavel "ativo" e seu tipo  

ativo = True
print(f"A variavel ativo aramazena um valor: {type(ativo)}")
os.system('exit')

#________________________________________________________________________
