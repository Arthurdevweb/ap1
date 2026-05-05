def calcular_producao(x):
    if x < 0: 
        return 0 
    

    producao = -(x**2) + (10 * x) + 50
    return producao

print(f"Produção com 2 máquinas: {calcular_producao(2)}")
print(f"Produção com -2 máquinas: {calcular_producao(-2)}")
