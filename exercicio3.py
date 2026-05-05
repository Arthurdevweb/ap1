def verificar_nivel(valor):
    if valor < 0:
        return "Negativo"
    elif valor < 10: 
        return "Baixo"
    else: 
        return "Alto"
    

print (verificar_nivel(5)) #Baixo
print (verificar_nivel(15)) #Alto 
print (verificar_nivel(-1)) #Negativo