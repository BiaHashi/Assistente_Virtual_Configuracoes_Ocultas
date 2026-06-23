class Assistente:
    def __init__(self):
        self.__idioma = "pt-BR"
        self.__modo_resposta = "Padrão"

    def set_idioma(self, idioma):
        if idioma in ["pt-BR", "en-US", "es-ES"]: # Realmente mudar para o idioma escolhido
            self.__idioma = idioma
            print(f"Idiomam mudado para {self.__idioma}")
        else:
            print("Idioma inválido.")

    def set_modo(self, modo_resposta):
        if modo_resposta in ["Padrão", "Educacional", "Divertido"]: # 
            self.__modo_resposta = modo_resposta
            print(f"Modo de resposta alterado para {self.__modo_resposta}")
        else:
            print("Modo inválido.")

    def responder(self, msg):
        return f"Modo: {self.__modo_resposta.upper()} | Idioma: {self.__idioma} | Você disse: {msg}"
    
