
#Questão 1

def soma (lista):
    return sum(lista)
          
#Questão 2

def pares (lista):
    return [x for x in lista if x % 2 == 0]

#Questão 3 

def maior (lista):
    return max(lista)

#Questão 4

def maiorqueX (lista, x):

    return [y for y in lista if y > x]

#Questão 5

def somaPares (lista):
    return sum(pares(lista))

#Questão 6

def verificaX (lista, x):

    if x in lista:
        return True 
    else:
        return False
    
#Questão 7

def inverter (lista):
    return lista[::-1]

#Questão 8

def ocorrenciaX (lista, x):
    return lista.count(x)

#Questão 9

def somaPositivos (lista):
    return sum(x for x in lista if x > 0)

#Questão 10

def produto (lista):
    resultado = 1
    for x in lista:
        resultado *= x
    return resultado

#Questão 11

def contaVogais (string):
    vogais = 'aeiouAEIOU'
    return sum(1 for char in string if char in vogais)

#Questão 12

def contaCaracteres (string):
    return len(string)

#Questão 13

def palindromo (string):
    string = string.replace(" ", "").lower()
    return string == string[::-1]

#Questão 14

def ocorrenciaCaracter (string, char):
    return string.count(char)

#Questão 15

def substituiCaracter (string, char_antigo, char_novo):
    return string.replace(char_antigo, char_novo)

#Questão 16
def contaMaiusEminus (string):
    maiusculas = sum(1 for char in string if char.isupper())
    minusculas = sum(1 for char in string if char.islower())
    return "o número de maiúsculas é {} e o número de minúsculas é {}".format(maiusculas, minusculas)

#Questão 17
def removeEspacos (string):
    return string.replace(" ", "")

#Questão 18
def primeiroCaracter (string):
    return string[0] if string else None