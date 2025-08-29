def extrair_primeiros_nomes(nomes_completos):
    primeiros_nomes = set()  
    for nome in nomes_completos:
        primeiro_nome = nome.strip().split()[0].capitalize()
        primeiros_nomes.add(primeiro_nome)
    return list(primeiros_nomes)

lista_de_nomes = [
    "Maria Clara",
    "Ana Carolina",
    "João Silva",
    "Ana Paula",
    "Maria Fernanda",
    "João Pedro",
    "Carlos Eduardo"
]
def extrair_primeiros_nomes(nomes_completos):
    primeiros_nomes = set()  
    for nome in nomes_completos:
        primeiro_nome = nome.strip().split()[0].capitalize()
        primeiros_nomes.add(primeiro_nome)
        

return sorted(list(primeiros_nomes))
primeiros_nomes_unicos = extrair_primeiros_nomes(lista_de_nomes)
print(primeiros_nomes_unicos)