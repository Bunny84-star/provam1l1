meme_dict = {
            "CRINGE": "Qualcosa di eccezionalmente strano o imbarazzante",
            "LOL": "Una risposta comune a qualcosa di divertente",
            "BRO": "un modo abbreviato di brother in inglese fratello per chiamarsi fra amici (spesso usato fra me e le mie amiche)"
            }

parola = input("Scrivi una parola che non capisci (usa solo lettere maiuscole!): ")

if parola in meme_dict.keys():
    # Cosa fare se la parola è stata trovata?
    print(meme_dict[parola])
else:
    # Cosa fare se la parola non è stata trovata?
    print("la parola cercata non è nel mio dizzionario")
