total_gasto = 0.0          
maior_gasto_valor = -1.0   
maior_gasto_nome = ""   

try:
    num_despesas = int(input("Quantas despesas você deseja registrar neste mês? "))
except ValueError:
    print("Entrada inválida. Por favor, insira um número inteiro.")
    # Define 0 para finalizar o programa imediatamente se a entrada for inválida
    num_despesas = 0


# Estrutura de Repetição (Laço 'for') para registrar cada despesa
for i in range(1, num_despesas + 1):
    print(f"\n--- Registro da Despesa {i} de {num_despesas} ---")
    
    # Solicitar o nome da despesa
    nome_despesa = input("Digite o nome da despesa (ex: Aluguel, Supermercado): ")
    
    # Loop de validação para garantir que o valor seja um número válido
    while True:
        try:
            # Solicitar o valor da despesa
            valor_despesa = float(input(f"Digite o valor de '{nome_despesa}': R$ "))
            if valor_despesa < 0:
                print("O valor da despesa deve ser positivo.")
                continue 
            break # Sai do loop se a entrada for válida
        except ValueError:
            print("Valor inválido. Por favor, digite um número (use ponto para decimais, se necessário).")


    total_gasto = total_gasto + valor_despesa
    

    if valor_despesa > maior_gasto_valor:
        maior_gasto_valor = valor_despesa # Atualiza o novo maior valor
        maior_gasto_nome = nome_despesa    # Armazena o nome da despesa correspondente


print("\n" + "="*50)
print("             RESUMO DO CONTROLE DE GASTOS")
print("="*50)


if num_despesas > 0:
    # 3. Operação Matemática: Cálculo da Média dos Gastos
    media_gasto = total_gasto / num_despesas
    
    # Exibição do Total Gasto
    print(f"Total Gasto no Mês: R$ {total_gasto:.2f}")
    
    # Exibição da Média dos Gastos
    print(f"Média dos Gastos: R$ {media_gasto:.2f}")
    
    # Exibição da Despesa Mais Cara
    print("\n--- Destaque ---")
    print(f"Despesa Mais Cara: {maior_gasto_nome}")
    print(f"Valor: R$ {maior_gasto_valor:.2f}")
else:
    # Caso nenhuma despesa tenha sido registrada
    print("Nenhuma despesa registrada. O controle de gastos está vazio.")

print("="*50)
print("Fim do Algoritmo.")