from funcoes import soma
from funcoes import pares
from funcoes import maior
from funcoes import maiorqueX
from funcoes import somaPares
from funcoes import verificaX
from funcoes import inverter
from funcoes import ocorrenciaX
from funcoes import somaPositivos
from funcoes import produto
from funcoes import contaVogais
from funcoes import contaCaracteres
from funcoes import palindromo
from funcoes import ocorrenciaCaracter
from funcoes import substituiCaracter
from funcoes import contaMaiusEminus
from funcoes import removeEspacos
from funcoes import primeiroCaracter

#Teste questão 1
print(soma([1, 2, 3, 4, 5])) # Esperado 15

#Teste questão 2
print(pares([1, 2, 3, 4, 5, 6])) # Esperado [2, 4, 6]

#Teste questão 3
print(maior([1, 2, 3, 4, 5])) # Esperado 5

#Teste questão 4
print(maiorqueX([1, 2, 3, 4, 5], 3)) # Esperado [4, 5]

#Teste questão 5
print(somaPares([1, 2, 3, 4, 5, 6])) # Esperado 12

#Teste questão 6
print(verificaX([1, 2, 3, 4, 5], 3)) # Esperado True

#Teste questão 7
print(inverter([1, 2, 3, 4, 5])) # Esperado [5, 4, 3, 2, 1]

#Teste questão 8
print(ocorrenciaX([1, 2, 3, 2, 4, 2], 2)) # Esperado 3

#Teste questão 9
print(somaPositivos([-1, 2, -3, 4, 5])) # Esperado 11

#Teste questão 10
print(produto([1, 2, 3, 4])) # Esperado 24

#Teste questão 11
print(contaVogais("Denini")) # Esperado 3

#Teste questão 12
print(contaCaracteres("Denini")) # Esperado 6

#Teste questão 13
print(palindromo("arara")) # Esperado True
print(palindromo("python")) # Esperado False

#Teste questão 14
print(ocorrenciaCaracter("Denini", "n")) # Esperado 2   

#Teste questão 15
print(substituiCaracter("banana", "n", "x")) # Esperado "baxaxa"

#Teste questão 16
print(contaMaiusEminus("Denini")) # Esperado (1, 5)

#Teste questão 17
print(removeEspacos("  Denini  ")) # Esperado "Denini"  

#Teste questão 18
print(primeiroCaracter("Denini")) # Esperado "D"

