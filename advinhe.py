import random
tent = int(1)

print ("|           Jogo da Advinhação           |")
print ("|Por favor, escolha a dificuldade        |")
print ("|1: Fácil - Entre 1 e 10                 |")
print ("|2: Médio - Entre 1 e 100                |")
print ("|3: Difícil - Entre 1 e 1000             |")
print ("|4: Personalizado - Você escolhe o 'teto'|")
print ()
esc = int(input("Qual será a dificuldade desejada:"))



if esc == 1:
    number = random.randint(1, 10)
    answer = int(input("Faça uma tentativa: "))
    while answer != number:
        if answer > number:
            print ("Incorreto! O número é MENOR, tente novamente")
            answer = int(input("Nova tentativa: "))
            tent += 1
        elif answer < number:
            print ("Incorreto! O número é MAIOR, tente novamente")
            answer = int(input("Nova tentativa: "))
            tent += 1
    else:
      print ("Parabéns! Você acertou em", tent, "tentativas")

if esc == 2:
    number = random.randint(1, 100)
    answer = int(input("Faça uma tentativa:"))
    while answer != number:
        if answer > number:
            print ("Incorreto! O número é MENOR, tente novamente")
            answer = int(input("Nova tentativa: "))
            tent += 1
        elif answer < number:
            print ("Incorreto! O número é MAIOR, tente novamente")
            answer = int(input("Nova tentativa: "))
            tent += 1
    else:
      print ("Parabéns! Você acertou em", tent, "tentativas")

if esc == 3:
    number = random.randint(1, 1000)
    answer = int(input("Faça uma tentativa:"))
    while answer != number:
        if answer > number:
            print ("Incorreto! O número é MENOR, tente novamente")
            answer = int(input("Nova tentativa: "))
            tent += 1
        elif answer < number:
            print ("Incorreto! O número é MAIOR, tente novamente")
            answer = int(input("Nova tentativa: "))
            tent += 1
    else:
      print ("Parabéns! Você acertou em", tent, "tentativas")

if esc == 4:
    lim = int(input("Qual será seu limite?"))
    number = random.randint(1, lim)
    print ("Faça uma tentativa:")
    answer = int(input())
    while answer != number:
        if answer > number:
            print ("Incorreto! O número é MENOR, tente novamente")
            answer = int(input("Nova tentativa: "))
            tent += 1
        elif answer < number:
            print ("Incorreto! O número é MAIOR, tente novamente")
            answer = int(input("Nova tentativa: "))
            tent += 1
    else:
      print ("Parabéns! Você acertou em", tent, "tentativas")