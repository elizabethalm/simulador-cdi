investimento_inicial= 3000
aporte_mensal= 0
meses= 12
taxa_mensal_cdi= 0.0101

saldo_atual = investimento_inicial
print(f"Saldo inicial: R${investimento_inicial:.2f}")

for mes in range(1, meses +1):
  saldo_atual = saldo_atual * (1 + taxa_mensal_cdi)

  saldo_atual = saldo_atual + aporte_mensal

  print(f"Mês {mes:02d} - Saldo: R${saldo_atual:.2f}")

print(f"Saldo final: R${saldo_atual:.2f}")