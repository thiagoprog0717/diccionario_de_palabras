meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "ROFL": "una respuesta a una broma",
            "CREEPY": "aterrador, siniestro",
            "SHEESH": "ligera desprobacion",
            "LORE": "historia o contexto"
            }
for i in range(5):
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
    if word in meme_dict.keys():
       print(meme_dict[word])
    else:
        print("lo lamento pero esta palabra no esta dentro de este diccionario")

