class FlashCard:
    def __init__(self, pergunta, resposta):
        self.pergunta = pergunta
        self.resposta = resposta
        self.facilidade = 2.5
        self.intervalo = 1

    def revisar(self, nota):
        if nota >= 4:
            # Aqui guardamos o resultado de volta na variável
            self.intervalo = round(self.intervalo * self.facilidade)
        else:
            self.intervalo = 1

    def __str__(self):
        return f"Pergunta: {self.pergunta} (Próxima revisão: {self.intervalo} dias)"


flashcards = [
    {
        "pergunta": "O que é um algoritmo?",
        "resposta": "Uma sequência finita de passos lógicos para resolver um problema."
    },
    {
        "pergunta": "Qual a diferença entre '==' e 'is' no Python?",
        "resposta": "'==' compara a igualdade de valores, 'is' compara a identidade (se são o mesmo objeto na memória)."
    },
    {
        "pergunta": "O que é o Princípio DRY na programação?",
        "resposta": "Don't Repeat Yourself (Não se repita): evitar a duplicidade de código usando funções ou classes."
    },
    {
        "pergunta": "O que acontece se você tentar mudar um valor dentro de uma Tupla?",
        "resposta": "O Python gera um TypeError, pois tuplas são estruturas de dados imutáveis."
    },
    {
        "pergunta": "Para que serve o bloco 'finally' em um try/except?",
        "resposta": "Para executar um código obrigatoriamente, independentemente de ter ocorrido um erro ou não."
    }
]
meu_deck = []
for item in flashcards:
    novo_card = FlashCard(item['pergunta'], item['resposta'])
    meu_deck.append(novo_card)

for card in meu_deck:
    print("-" * 30)
    print(card)  # Usa o __str__
    input("Pressione Enter para ver a resposta...")
    print(f"Resposta: {card.resposta}")

    # O bloco abaixo AGORA está dentro do loop de cada card
    while True:
        try:
            nota = int(input("Qual nota você dá (0 a 5): "))
            if 0 <= nota <= 5:
                break
            else:
                print("Por favor, digite um número de 0 a 5.")
        except ValueError:
            print("Entrada inválida! Digite apenas números.")

    # Chamamos o método para o card atual antes de ir para o próximo
    card.revisar(nota)
    print(f"Novo intervalo: {card.intervalo} dias.\n")

print("--- Sessão de Estudos Finalizada! ---")
