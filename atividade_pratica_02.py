# ============================================
# Atividade Prática 02 - Python
# Nome: Alexandre Luis de Souza
# ============================================

# 1 - Conversor de Moeda
print("=== 1 - Conversor de Moeda ===")

valor_reais = 100.00
taxa_dolar = 5.60
taxa_euro = 6.60

valor_dolar = valor_reais / taxa_dolar
valor_euro = valor_reais / taxa_euro

print(f"Valor em Reais: R$ {valor_reais:.2f}")
print(f"Valor em Dólares: US$ {valor_dolar:.2f}")
print(f"Valor em Euros: € {valor_euro:.2f}")

print("\n")

# 2 - Calculadora de Desconto
print("=== 2 - Calculadora de Desconto ===")

produto = "Camiseta"
preco_original = 50.00
desconto_percentual = 20

valor_desconto = preco_original * (desconto_percentual / 100)
preco_final = preco_original - valor_desconto

print(f"Produto: {produto}")
print(f"Preço original: R$ {preco_original:.2f}")
print(f"Desconto: {desconto_percentual}%")
print(f"Valor do desconto: R$ {valor_desconto:.2f}")
print(f"Preço final: R$ {preco_final:.2f}")

print("\n")

# 3 - Calculadora de Média Escolar
print("=== 3 - Calculadora de Média Escolar ===")

nota1 = 7.5
nota2 = 8.0
nota3 = 6.5

media = (nota1 + nota2 + nota3) / 3

print(f"Nota 1: {nota1}")
print(f"Nota 2: {nota2}")
print(f"Nota 3: {nota3}")
print(f"Média final: {media:.2f}")

print("\n")

# 4 - Calculadora de Consumo de Combustível
print("=== 4 - Consumo de Combustível ===")

distancia = 300  # km
combustivel = 25  # litros

consumo_medio = distancia / combustivel

print(f"Distância percorrida: {distancia} km")
print(f"Combustível gasto: {combustivel} litros")
print(f"Consumo médio: {consumo_medio:.2f} km/l")

print("\n")

# 5 - Calculadora de Soma com Entrada do Usuário
print("=== 5 - Soma de Dois Valores ===")

A = int(input("Digite o primeiro valor (A): "))
B = int(input("Digite o segundo valor (B): "))

X = A + B

print(f"X = {X}")

print("\n")

# 6 - Calculadora de Salário por Horas Trabalhadas
print("=== 6 - Cálculo de Salário ===")

numero_funcionario = int(input("Digite o número do funcionário: "))
horas_trabalhadas = int(input("Digite as horas trabalhadas: "))
valor_por_hora = float(input("Digite o valor por hora: "))

salario = horas_trabalhadas * valor_por_hora

print(f"Funcionário Nº {numero_funcionario}")
print(f"Salário = R$ {salario:.2f}")
