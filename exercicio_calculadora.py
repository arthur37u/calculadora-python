#calculadora exercicio
while True:#garante o funcionamento da calculadora 
  numero01= input("Digite um numero: ")
  numero02= input("Digite outro numero: ")
  operador =  input("digite o operador (+-/*): ")
  numeros_validos= None#inviabiliza o codigo prosseguir com dados sem ser float

  try:#faz a conversão dos dados para float e caso positivo permite o continuidade do codigo
   num_1_float = float(numero01)
   num_2_float = float(numero02)
   numeros_validos = True
  except:#caso não consiga o none continua 
   numeros_validos = None
  if numeros_validos is None:
   print("um ou ambos os numeros digitados sao invalidos. ")
   continue

  operadores_permitidos ="+-/*"#checagem dos operadores pra conta 
  if operador not in operadores_permitidos:
   print("O operador digitado é inválido ")
   continue
  if len(operador)>1:
   print("Digite apenas uma operador.")
   continue
  #realização das contas
  if operador == "+":
    print(f"{numero01} + {numero02} = ", num_1_float + num_2_float )
  elif operador == "-":
   print(f"{numero01} - {numero02} = ", num_1_float - num_2_float )
  elif operador == "*":
   print(f"{numero01} X {numero02} = ", num_1_float * num_2_float )
  elif operador == "/":
   print(f"{numero01} / {numero02} = ", num_1_float / num_2_float )
  else:#em caso de erro muito grave 
   print('Voce nao deveria chegar aqui')

  sair= input("se deseja sair digite (s) ").lower().startswith("s")  
  if sair == True:
   break

