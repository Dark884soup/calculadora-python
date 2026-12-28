print("===== CALCULADORA PYTHON =====")

numero1 = float(input("Digite o primeiro número: "))
operacao = input("Digite a operação (+, -, *, /): ")
numero2 = float(input("Digite o segundo número: "))

if operacao == "+":
    resultado = numero1 + numero2

elif operacao == "-":
    resultado = numero1 - numero2

elif operacao == "*":
    resultado = numero1 * numero2

elif operacao == "/":
    if numero2 != 0:
        resultado = numero1 / numero2
    else:
        resultado = None
        print("Não é possível dividir por zero!")

else:
    resultado = None
    print("Operação inválida!")

if resultado is not None:
    print("Resultado:", resultado)
