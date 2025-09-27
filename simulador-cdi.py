investimento_inicial= float(input("Digite o investimento inicial: R$"))
aporte_mensal= float(input("Digite o aporte mensal: R$"))
meses= int(input("Por quantos meses pretende investir? "))
percentual_cdi= float(input("Qual o percentual do CDI? "))

taxa_anual_cdi= 0.1288
taxa_mensal_base= (1 + taxa_anual_cdi) ** (1/12) -1
taxa_mensal_final= taxa_mensal_base * (percentual_cdi/100)

saldo_atual = investimento_inicial

print(f"Saldo inicial: R${investimento_inicial:.2f}")

for mes in range(1, meses +1):
  saldo_atual= saldo_atual * (1 + taxa_mensal_final)

  saldo_atual = saldo_atual + aporte_mensal

  print(f"Mês {mes:02d} - Saldo: R${saldo_atual:.2f}")

print(f"Saldo final: R${saldo_atual:.2f}")