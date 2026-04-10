#Esse código é uma calculadora simples, onde o usuário pode escolher qual operação deseja fazer, e depois inserir os números para realizar a operação escolhida.
print ("|Calculadora de números|")
print ("|Você deseja fazer qual|")
print ("|1 = Soma              |")
print ("|2 = Subtração         |")
print ("|3 = Multiplicação     |")
print ("|4 = Divisão           |")
print ("|______________________|")
answer = int(input("Digite o número da operação que deseja fazer: "))



#Aqui é o código para definir qual operação o usuário deseja fazer, e depois pedir os números para realizar a operação escolhida.
if answer == 1:
    print ("Qual o seu primeiro número?")

    x = int(input())

    print ("Qual o seu segundo número?")

    y = int(input())

    print ("Sua soma é igual á ", x + y)

elif answer == 2:
     print ("Qual o seu primeiro número?")
     x = int(input())
     print ("Qual o seu segundo número?")
     y = int(input())
     print ("Sua subtração é igual á ", x - y)

elif answer == 3:
     print ("Qual o seu primeiro número?")
     x = int(input())
     print ("Qual o seu segundo número?")
     y = int(input())
     print ("Sua multiplicação é igual á ", x * y)

elif answer == 4:
     print ("Qual o seu primeiro número?")
     x = int(input())
     print ("Qual o seu segundo número?")
     y = int(input())
     print ("Sua divisão é igual á ", x / y)
     
else: 
     print ("Número inválido! Tente novamente.")


