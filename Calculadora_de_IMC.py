weight = float(input("Qual é o seu peso (em kg)? - "))
height = float(input("Qual é a sua altura (em M)? - "))
gender = str(input("Qual é o seu gênero biologico (M = homem, F = Mulher)? - "))

IMC = weight/(height*height)

if gender == "M" or "m":
  if IMC >= 20 and IMC < 25:
    print(f"O seu IMC é {IMC:.2f}, estando classificado como Normal")
  elif IMC >= 25 and IMC < 30:
    print(f"O seu IMC é {IMC:.2f}, estando classificado como Levemente Obeso")
  elif IMC >= 30 and IMC < 35:
    print(f"O seu IMC é {IMC:.2f}, estando classificado como Obeso I")
  elif IMC >= 35 and IMC < 40:
    print(f"O seu IMC é {IMC:.2f}, estando classificado como Obeso II")
  elif IMC >= 40:
    print(f"O seu IMC é {IMC:.2f}, estando classificado como Obeso III")


if gender == "F" or gender == "f":
  if IMC >= 19 and IMC < 24:
    print(f"O seu IMC é {IMC:.2f}, estando classificado como Normal")
  elif IMC >= 24 and IMC < 29:
    print(f"O seu IMC é {IMC:.2f}, estando classificado como Levemente Obeso")
  elif IMC >= 29 and IMC < 34:
    print(f"O seu IMC é {IMC:.2f}, estando classificado como Obeso I")
  elif IMC >= 34 and IMC < 39:
    print(f"O seu IMC é {IMC:.2f}, estando classificado como Obeso II")
  elif IMC >= 39:
    print(f"O seu IMC é {IMC:.2f}, estando classificado como Obeso III")
