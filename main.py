# ==================================================
# Sistema de Gerenciamento de Frota de Veículos
# ==================================================

from carroPasseio import carroPasseio
from caminhaoCarga import caminhaoCarga

if __name__ == "__main__":
    print("\n🚗 --- Cadastro de Carro de Passeio ---")
    carro = carroPasseio("Fiat", "Cronos", 2018, "1SA2709", "Preto", 40000, 4, "Gasolina")  #(Meu carro de passeio favorito! :D)
    carro.exibir_informacoes(detalhado=False)
    carro.exibir_informacoes(detalhado=True)
    carro.registrar_manutencao("Troca de óleo", 250)
    carro.calcular_depreciacao(5, taxa_extra=0.07)

    print("\n🚚 --- Cadastro de Caminhão de Carga ---")
    caminhao = caminhaoCarga("Volkswagen", "Constellation", 2020, "CHS1234", "Vermelho", 130000, 30, 6)
    caminhao.exibir_informacoes(detalhado=False)
    caminhao.exibir_informacoes(detalhado=True)
    caminhao.registrar_manutencao("Revisão geral", 1800)
    caminhao.registrar_vistoria("Verificação de pneus", 0)

