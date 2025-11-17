import pygame
from scripts.jogador import Jogador
from scripts.perguntas import Pergunta
from scripts.interfaces import Texto, Botao

class Menu:
    def __init__(self, tela):
        self.tela = tela
        self.titulo = Texto(tela, "🌍 Crônicas do Tempo", 180, 40, (255, 255, 255), 60)

        nomes = ["Egito Antigo", "Idade Média", "Revolução Industrial", "Século XX", "Era Digital"]
        cores = [(218,165,32), (128,0,128), (0,100,200), (100,100,100), (0,200,150)]
        self.botoes_fases = []
        for i, (nome, cor) in enumerate(zip(nomes, cores)):
            x, y = 250, 140 + i * 70
            self.botoes_fases.append(Botao(self.tela, nome, x, y, 300, 50, cor, (255, 255, 255)))

    def atualizar(self, eventos):
        self.tela.fill((15, 15, 40))
        self.titulo.desenhar()

        for i, botao in enumerate(self.botoes_fases):
            botao.desenhar()
            if botao.get_click(eventos):
                return f"fase_{i}"

        return "menu"


class Partida:
    def __init__(self, tela, fase_id=0):
        self.tela = tela
        self.jogador = Jogador(tela, 100, 300)

        # Lista de fases com perguntas
        self.fases = [
            [  # Egito Antigo
                Pergunta(tela, "Quem construiu as pirâmides?", ["Faraós", "Romanos", "Gregos", "Maias"], "A"),
                Pergunta(tela, "Qual rio foi essencial para o Egito?", ["Nilo", "Tigre", "Eufrates", "Amazonas"], "A")
            ],
            [  # Idade Média
                Pergunta(tela, "Qual era o sistema político da Idade Média?", ["Democracia", "Feudalismo", "República", "Monarquia"], "B"),
                Pergunta(tela, "Quem eram os cavaleiros medievais?", ["Soldados", "Sacerdotes", "Comerciantes", "Camponeses"], "A")
            ],
            [  # Revolução Industrial
                Pergunta(tela, "O que marcou a Revolução Industrial?", ["Robôs", "Fábricas", "Internet", "Carros elétricos"], "B"),
                Pergunta(tela, "Qual invenção foi importante?", ["Máquina a vapor", "Computador", "Telefone celular", "Drone"], "A")
            ],
            [  # Século XX
                Pergunta(tela, "Qual guerra ocorreu em 1939-1945?", ["Primeira Guerra", "Segunda Guerra", "Fria", "Civil"], "B"),
                Pergunta(tela, "Quem inventou a lâmpada elétrica?", ["Edison", "Tesla", "Newton", "Einstein"], "A")
            ],
            [  # Era Digital
                Pergunta(tela, "Qual tecnologia revolucionou a comunicação?", ["Internet", "Telégrafo", "Telefone", "Rádio"], "A"),
                Pergunta(tela, "O que é IA?", ["Inteligência Artificial", "Indústria Automática", "Informação Avançada", "Inovação Agrícola"], "A")
            ]
        ]

        self.fase_atual = fase_id
        self.indice_pergunta = 0
        self.estado = f"fase_{fase_id}"
        self.mensagem = None
        self.tempo_mensagem = 0
        self.aguardando_transicao = False

        # Lista de fases já jogadas
        self.fases_jogadas = set()

    def atualizar(self, eventos):
        self.tela.fill((30, 30, 80))
        self.jogador.atualizar()
        self.jogador.desenhar()

        # Marca a fase atual como jogada
        self.fases_jogadas.add(self.fase_atual)

        perguntas = self.fases[self.fase_atual]

        if self.indice_pergunta < len(perguntas):
            pergunta = perguntas[self.indice_pergunta]

            if not self.aguardando_transicao:
                pergunta.desenhar()
                resultado = pergunta.verificar_resposta(eventos)
                if resultado is not None:
                    if resultado:
                        self.mensagem = Texto(self.tela, "✅ Resposta correta!", 250, 500, (0,255,0), 30)
                        self.aguardando_transicao = True
                        self.tempo_mensagem = pygame.time.get_ticks()
                    else:
                        self.mensagem = Texto(self.tela, "❌ Tente novamente!", 250, 500, (255,0,0), 30)
                        self.tempo_mensagem = pygame.time.get_ticks()
            else:
                if pygame.time.get_ticks() - self.tempo_mensagem > 1200:
                    self.indice_pergunta += 1
                    self.mensagem = None
                    self.aguardando_transicao = False
        else:
            # Fase concluída
            if not self.mensagem:
                self.mensagem = Texto(self.tela, f"🏆 Fase {self.fase_atual+1} concluída!", 200, 500, (255,255,0), 30)
                self.tempo_mensagem = pygame.time.get_ticks()
            elif pygame.time.get_ticks() - self.tempo_mensagem > 1800:
                # Procurar próxima fase não jogada
                proxima = None
                for i in range(len(self.fases)):
                    if i not in self.fases_jogadas:
                        proxima = i
                        break

                if proxima is not None:
                    self.fase_atual = proxima
                    self.indice_pergunta = 0
                    self.mensagem = None
                else:
                    # Todas as fases concluídas
                    self.mensagem = Texto(self.tela, "🎉 Parabéns! Você terminou todas as fases!", 100, 300, (0,255,255), 40)
                    return "fim"

        if self.mensagem:
            self.mensagem.desenhar()

        return self.estado
