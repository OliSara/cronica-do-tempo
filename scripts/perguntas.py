from scripts.interfaces import Texto, Botao

class Pergunta:
    def __init__(self, tela, enunciado, alternativas, correta):
        self.tela = tela
        self.enunciado = Texto(tela, enunciado, 50, 50, (255,255,255), 30)
        self.alternativas = []
        self.correta = correta

        # criar botões para alternativas
        y = 120
        letras = ["A","B","C","D"]
        for i, alt in enumerate(alternativas):
            botao = Botao(tela, f"{letras[i]}) {alt}", 50, y, 300, 40, (0,100,200), (255,255,255))
            self.alternativas.append((letras[i], botao))
            y += 60

    def desenhar(self):
        self.enunciado.desenhar()
        for _, botao in self.alternativas:
            botao.desenhar()

    def verificar_resposta(self,eventos):
        for letra, botao in self.alternativas:
            if botao.get_click(eventos):
                return letra == self.correta
        return None
