# Avaliação Ciclo 1 - Estrutura de Dados
Professor: William Firmino
Componente: Isabel Marçano Moura da Paz


 # Sistema de Gerenciamento de Frota de Veículos
    # Descrição do Projeto:
        Este projeto tem como finalidade gerenciar uma frota de veículos (carros e caminhões) por meio da aplicação de conceitos de Programação Orientada a Objetos (POO) em Python. 
        Ele simula um sistema voltado para empresas de transporte, locadoras ou instituições que necessitam monitorar, registrar e analisar informações relacionadas aos seus veículos.

# --------------------------------------------------------------------
    # Principais Funcionalidades: 
        - Cadastro de veículos (carros de passeio e caminhões de carga);
        - Registro de manutenção e vistoria;
        - Exibição de informações detalhadas ou resumidas;
        - Cálculo de depreciação com base no tempo de uso;
        - Aplicação de herança, polimorfismo e encapsulamento;

# --------------------------------------------------------------------
    # Explicação das Classes e Métodos:
        1. Classe Base (Superclasse) - Veículo (veiculo)
            Representa a estrutura genérica de qualquer veículo. As demais classes (carroPasseio e caminhaoCarga) herdam seus atributos dela.

                // Atributos Encapsulados:
                    _marca: marca do veículo
                    _modelo: modelo do veículo
                    _ano_fabricacao: ano de fabricação
                    _chassi: número de chassi
                    _cor: cor do veículo
                    _quilometragem: quilometragem atual

                // Métodos:
                    registrar_manutencao(tipo, custo) - Exibe uma mensagem simulando o registro de manutenção com o tipo e o custo.
                    exibir_informacoes(detalhado=False) - Mostra as informações do veículo. Se detalhado=True, exibe todos os dados do objeto.

                // Encapsulamento (Getters e Setters):
                    @property quilometragem - retorna a quilometragem atual.
                    @quilometragem.setter - atualiza a quilometragem, impedindo valores negativos.

        2. Subclasse - Carro de Passeio (carroPasseio)
            Herdeira de Veículo, representa veículos de passeio.

                // Atributos Adicionais: 
                    _numero_portas: número de portas do carro
                    _tipo_combustivel: tipo de combustível (gasolina, etanol, elétrico etc.)

                // Métodos Específicos: 
                    calcular_depreciacao(anos_uso, taxa_extra=0.05) - Calcula uma depreciação simbólica com base nos anos de uso e em uma taxa extra.
                        Fórmula: valor depreciado = anos_uso * taxa_extra * 100

                    exibir_informacoes(detalhado=False) - Sobrescreve o método da superclasse, adicionando dados do carro (portas e combustível).

         3. Subclasse - Caminhão de Carga (caminhaoCarga)
            Herdeira de Veiculo, representa veículos de transporte de carga.

                // Atributos Adicionais: 
                    _capacidade_toneladas: capacidade máxima de carga
                    _eixos: número de eixos do caminhão

                // Métodos Específicos: 
                    registrar_vistoria(motivo, multa=0) - Simula o registro de uma vistoria no caminhão, incluindo o motivo e o valor da multa (se houver).
                    exibir_informacoes(detalhado=False) - Sobrescreve o método da classe base, exibindo também a capacidade e o número de eixos.

# --------------------------------------------------------------------
    # Explicação do Main: 
        4. Main 
            Responsável por executar o sistema e demonstrar o uso das classes.

            // Fluxo de Execução:

                a. Cria um objeto da classe carroPasseio;
                b. Exibe informações resumidas e detalhadas;
                c. Registra uma manutenção;
                d. Calcula a depreciação do carro;
                e. Cria um objeto da classe caminhaoCarga;
                f. Exibe informações e registra vistoria e manutenção;

# --------------------------------------------------------------------
    # Exemplos de Execução:
        1. Carro de Passeio
            carro = CarroPasseio("Fiat", "Cronos", 2018, "1SA2709", "Preto", 40000, 4, "Gasolina")
            carro.exibir_informacoes(detalhado=False)
            carro.exibir_informacoes(detalhado=True)
            carro.registrar_manutencao("Troca de óleo", 250)
            carro.calcular_depreciacao(5, taxa_extra=0.07)

            /// Saída esperada:
                🚗 --- Cadastro de Carro de Passeio ---
                Fiat Cronos - 40000 km
                --- Detalhes do Veículo ---
                Marca: Fiat
                Modelo: Cronos
                Ano de Fabricação: 2018
                Chassi: 1SA2709
                Cor: Prata
                Quilometragem: 40000 km
                Número de Portas: 4
                Tipo de Combustível: Gasolina
                [MANUTENÇÃO] O veículo Cronos (Troca de óleo) teve custo de R$250.00.
                [DEPRECIAÇÃO] O carro Cronos depreciou R$35.00 após 5 anos.

        2. Caminhão de Carga
            caminhao = CaminhaoCarga("Volkswagen", "Constellation", 2022, "CHS1234", "Vermelho", 130000, 30, 6)
            caminhao.exibir_informacoes(detalhado=False)
            caminhao.exibir_informacoes(detalhado=True)
            caminhao.registrar_manutencao("Revisão geral", 1800)
            caminhao.registrar_vistoria("Verificação de pneus", 0)

            /// Saída esperada:
                🚚 --- Cadastro de Caminhão de Carga ---
                Volkswagen Constellation - 130000 km
                --- Detalhes do Veículo ---
                Marca: Volkswagen
                Modelo: Constellation
                Ano de Fabricação: 2022
                Chassi: CHS1234
                Cor: Vermelho
                Quilometragem: 130000 km
                Capacidade: 30 toneladas
                Eixos: 6
                [MANUTENÇÃO] O veículo Constellation (Revisão geral) teve custo de R$1800.00.
                [VISTORIA] Caminhão Constellation: Motivo - Verificação de pneus. Multa: R$0.00

#

