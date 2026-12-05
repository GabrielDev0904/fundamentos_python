receitas = {
    "macarronada": ["macarrão", "molho branco"],
    "arroz de forno": ["arroz", "bacon", "queijo"],
    "Tapioca": ["Leite condensado", "coco ralado", "tapioca"],
    "Omelete": ["ovo", "Bacon"]
}

def sortear_cardapio(dias):
    return random.sample(list(receitas), dias)

try:
    dias_usuario = int(input("quantos dias vamos planejar?"))
    sortear_cardapio(dias_usuario)

except ValueError:
    print("xiiiii deu errado ein")