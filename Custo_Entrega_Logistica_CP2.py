#  SISTEMA DE CUSTO DE ENTREGA - LOGÍSTICA
#  Equação de 2º Grau
#
#  PROBLEMA:
#  Uma empresa de logística quer saber quantos pacotes
#  pode entregar por dia sem ultrapassar um custo máximo.
#
#  MODELO:
#       C(x) = 0.5x² + 10x + 200
#
#  Onde:
#    x = número de pacotes entregues por dia
#    0.5x² = custo variável (combustível, horas extras)
#    10x   = custo por pacote (mão de obra, embalagem)
#    200   = custo fixo diário (aluguel do galpão, seguro)

from sympy import symbols, Eq, solve

x = symbols('x')

print("=" * 50)
print("  SIMULADOR DE CUSTO DE ENTREGA")
print("  Modelagem por Equação de 2º Grau")
print("=" * 50)
print("  Modelo: C(x) = 0.5x² + 10x + 200")

print("  Simulação de custos por volume de entrega:")

for qtd in [20, 50, 100]:
    resultado = 0.5 * qtd ** 2 + 10 * qtd + 200
    print(f"  {qtd} pacotes/dia  →  R$ {resultado:.2f}")

print("-" * 50)
print("  CÁLCULO INVERSO")
print("  Dado um custo máximo, quantos pacotes posso entregar?")
print("-" * 50)

custo_alvo = float(input("  Digite o custo diário máximo (R$): "))

equacao = Eq(0.5 * x ** 2 + 10 * x + 200, custo_alvo)
solucoes = solve(equacao, x)

print(f"  Equação: 0.5x² + 10x + 200 = {custo_alvo}")

encontrou = False
for s in solucoes:
    if s > 0:
        print(f"  → A empresa pode entregar até {float(s):.1f} pacotes/dia")
        encontrou = True

if not encontrou:
    print("  → Custo inválido. O mínimo possível é R$ 200,00 (custo fixo).")

print("=" * 50)
print("  Simulação concluída.")
print("=" * 50)