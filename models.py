class Usuario:
    def __init__(self, nome, cargo_alvo):
        self.nome = nome
        self.cargo_alvo = cargo_alvo
        self.horas_estudadas = 0.0
        self.pontuacao_geral = 0
        self.nivel = 0

    def registrar_estudo(self, horas):
        self.horas_estudadas += horas
        if self.pontuacao_geral >= 600:
            self.pontuacao_geral += int(horas * 15)
            xp_ganho = int(horas * 15)
            status = "XP Mestre"
        else:
            self.pontuacao_geral += int(horas * 10)
            xp_ganho = int(horas * 10)
            status = "XP Normal"
        print(f"Sucesso! +{xp_ganho} pontos adquiridos ({status})")

    def exibir_perfil(self):
        if self.pontuacao_geral < 100:
            nivel = "Iniciante"
        elif self.pontuacao_geral < 300:
            nivel = "Intermediario"
        elif self.pontuacao_geral < 600:
            nivel = "Concurseiro Elite"
        else:
            nivel = "Mestre dos Concursos"
        print("\n" + "="*30)
        print(f"ESTUDANTE: {self.nome}")
        print(f"ALVO: {self.cargo_alvo}")
        print(f"Nivel: {nivel}")
        print(
            f"TOTAL: {self.horas_estudadas}h | RANK: {self.pontuacao_geral} pts")
        print("="*30)

    def verificar_meta(self, meta):
        if self.horas_estudadas >= meta:
            print(
                f" Meta batida! Você está pronto para ser {self.cargo_alvo}!")
        else:
            faltam = meta - self.horas_estudadas
            print(f" Faltam {faltam:.1f} horas para atingir sua meta.")


class UsuarioPremium(Usuario):
    def __init__(self, nome, cargo, plano):
        super().__init__(nome, cargo)
        self.plano = plano

    def registrar_estudo(self, horas):
        bonus_premium = horas * 20
        self.pontos += bonus_premium
        print(
            f"💎 [PREMIUM] {self.nome} ganhou {bonus_premium} pontos (Dobro de XP!)")

    def exibir_perfil(self):
        if self.pontuacao_geral < 100:
            nivel = "Iniciante"
        elif self.pontuacao_geral < 300:
            nivel = "Intermediario"
        elif self.pontuacao_geral < 600:
            nivel = "Concurseiro Elite"
        else:
            nivel = "Mestre dos Concursos"
        print("\n" + "="*30)
        print(f"ESTUDANTE: {self.nome}")
        print(f"ALVO: {self.cargo_alvo}")
        print(f"Nivel: {nivel}")
        print(f"Plano: {self.plano}")
        print(
            f"TOTAL: {self.horas_estudadas}h | RANK: {self.pontuacao_geral} pts")
        print("="*30)
