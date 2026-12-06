# 📊 Tabela: PCPRECO

### Estrutura de Colunas e Restrições

 Tabela                 Coluna Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRECO                CODPROD  NUMBER(6,0)                                             Sem descrição            OPERACIONAL                        —
PCPRECO              DATAALTER         DATE                                             Sem descrição            OPERACIONAL                        —
PCPRECO              CUSTOREAL NUMBER(18,6)                                             Sem descrição            OPERACIONAL                        —
PCPRECO              PVENDAANT NUMBER(18,6)                                             Sem descrição            OPERACIONAL                        —
PCPRECO                 PVENDA NUMBER(18,6)                                             Sem descrição            OPERACIONAL                        —
PCPRECO                 ROTINA VARCHAR2(40)                                             Sem descrição            OPERACIONAL                        —
PCPRECO          PERDESCMAXANT NUMBER(10,2)                                             Sem descrição            OPERACIONAL                        —
PCPRECO             PERDESCMAX NUMBER(10,2)                                             Sem descrição            OPERACIONAL                        —
PCPRECO                POFERTA NUMBER(10,2)                                             Sem descrição            OPERACIONAL                        —
PCPRECO             POFERTAANT NUMBER(10,2)                                             Sem descrição            OPERACIONAL                        —
PCPRECO              NUMREGIAO  NUMBER(4,0)                                             Sem descrição            OPERACIONAL                        —
PCPRECO              MATRICULA  NUMBER(8,0)                                             Sem descrição            OPERACIONAL                        —
PCPRECO               CUSTOFIN NUMBER(18,6)                                             Sem descrição            OPERACIONAL                        —
PCPRECO        PERDESCAUTORANT  NUMBER(6,3)                                             Sem descrição            OPERACIONAL                        —
PCPRECO           PERDESCAUTOR  NUMBER(6,3)                                             Sem descrição            OPERACIONAL                        —
PCPRECO         QTDESCAUTORANT  NUMBER(6,0)                                             Sem descrição            OPERACIONAL                        —
PCPRECO            QTDESCAUTOR  NUMBER(6,0)                                             Sem descrição            OPERACIONAL                        —
PCPRECO            CODAUXILIAR NUMBER(16,0)                                             Sem descrição            OPERACIONAL                        —
PCPRECO              CODFILIAL  VARCHAR2(2)                                             Sem descrição            OPERACIONAL                        —
PCPRECO                    OBS VARCHAR2(80)   Motivo da Precificação abaixo da Margem Atual            OPERACIONAL                        —
PCPRECO         MARGEMIDEALANT NUMBER(12,6)                Valor da Margem Ideal Anterior.             OPERACIONAL                        —
PCPRECO       MARGEMIDEALATUAL NUMBER(12,6)                   Valor da Margem Ideal Atual.             OPERACIONAL                        —
PCPRECO      QTMINATACANTERIOR NUMBER(22,8)         Quantidade mínima de atacado anterior.             OPERACIONAL                        —
PCPRECO                PTABELA NUMBER(18,6)      Simulação do preço futuro de venda/atual.             OPERACIONAL                        —
PCPRECO             PTABELAANT NUMBER(18,6)   Simulação do preço futuro de venda/anterior.             OPERACIONAL                        —
PCPRECO     MARGEMIDEALATACANT NUMBER(18,6)                  Gravar margem Ideal Anterior.             OPERACIONAL                        —
PCPRECO   MARGEMIDEALATUALATAC NUMBER(18,6)                           Gravar margem Ideal.             OPERACIONAL                        —
PCPRECO             PVENDAATAC NUMBER(12,3)           Indica o preço de venda por atacado.             OPERACIONAL                        —
PCPRECO            POFERTAATAC NUMBER(12,2)          Indica o preço de oferta por atacado.             OPERACIONAL                        —
PCPRECO         POFERTAATACANT NUMBER(12,2) Indica o preço de oferta por atacado anterior.             OPERACIONAL                        —
PCPRECO          PVENDAATACANT NUMBER(12,3)    Indica preço da venda por atacado anterior.             OPERACIONAL                        —
PCPRECO            DTOFERTAINI         DATE               Indica a data de oferta inicial.             OPERACIONAL                        —
PCPRECO            DTOFERTAFIM         DATE                 Indica a data de oferta final.             OPERACIONAL                        —
PCPRECO        DTOFERTAATACINI         DATE       Indica a data de oferta atacado inicial.             OPERACIONAL                        —
PCPRECO        DTOFERTAATACFIM         DATE         Indica a data de oferta atacado final.             OPERACIONAL                        —
PCPRECO         QTMINATACATUAL NUMBER(22,8)            Quantidade mínima de atacado atual.             OPERACIONAL                        —
PCPRECO    PERDESCMAXTABBALCAO NUMBER(10,2)                        % desconto futuro balcão            OPERACIONAL                        —
PCPRECO PERDESCMAXTABBALCAOANT NUMBER(10,2)               % desconto futuro balcão anterior            OPERACIONAL                        —
PCPRECO           MOTIVOOFERTA VARCHAR2(60)                                Motivo da oferta            OPERACIONAL                        —
PCPRECO               PROGRAMA VARCHAR2(40)             Programa responsavel pela alteração            OPERACIONAL                        —
PCPRECO            USUARIOREDE VARCHAR2(40)                           Grava usuário da rede            OPERACIONAL                        —
PCPRECO                MAQUINA VARCHAR2(40)                                 Nome da máquina            OPERACIONAL                        —
PCPRECO                PVENDA1 NUMBER(18,6)                                   Preço venda 1            OPERACIONAL                        —
PCPRECO                PVENDA2 NUMBER(18,6)                                   Preço venda 2            OPERACIONAL                        —
PCPRECO                PVENDA3 NUMBER(18,6)                                   Preço venda 3            OPERACIONAL                        —
PCPRECO                PVENDA4 NUMBER(18,6)                                   Preço venda 4            OPERACIONAL                        —
PCPRECO                PVENDA5 NUMBER(18,6)                                   Preço venda 5            OPERACIONAL                        —
PCPRECO                PVENDA6 NUMBER(18,6)                                   Preço venda 6            OPERACIONAL                        —
PCPRECO                PVENDA7 NUMBER(18,6)                                   Preço venda 7            OPERACIONAL                        —
PCPRECO             PVENDA1ANT NUMBER(18,6)                          Preço venda anterior 1            OPERACIONAL                        —
PCPRECO             PVENDA2ANT NUMBER(18,6)                          Preço venda anterior 2            OPERACIONAL                        —
PCPRECO             PVENDA3ANT NUMBER(18,6)                          Preço venda anterior 3            OPERACIONAL                        —
PCPRECO             PVENDA4ANT NUMBER(18,6)                          Preço venda anterior 4            OPERACIONAL                        —
PCPRECO             PVENDA5ANT NUMBER(18,6)                          Preço venda anterior 5            OPERACIONAL                        —
PCPRECO             PVENDA6ANT NUMBER(18,6)                          Preço venda anterior 6            OPERACIONAL                        —
PCPRECO             PVENDA7ANT NUMBER(18,6)                          Preço venda anterior 7            OPERACIONAL                        —
PCPRECO            PTABELA1ANT NUMBER(18,6)                         Preço tabela anterior 1            OPERACIONAL                        —
PCPRECO            PTABELA2ANT NUMBER(18,6)                         Preço tabela anterior 2            OPERACIONAL                        —
PCPRECO            PTABELA3ANT NUMBER(18,6)                         Preço tabela anterior 3            OPERACIONAL                        —
PCPRECO            PTABELA4ANT NUMBER(18,6)                         Preço tabela anterior 4            OPERACIONAL                        —
PCPRECO            PTABELA5ANT NUMBER(18,6)                         Preço tabela anterior 5            OPERACIONAL                        —
PCPRECO            PTABELA6ANT NUMBER(18,6)                         Preço tabela anterior 6            OPERACIONAL                        —
PCPRECO            PTABELA7ANT NUMBER(18,6)                         Preço tabela anterior 7            OPERACIONAL                        —
PCPRECO               PTABELA1 NUMBER(18,6)                                  Preço tabela 1            OPERACIONAL                        —
PCPRECO               PTABELA2 NUMBER(18,6)                                  Preço tabela 2            OPERACIONAL                        —
PCPRECO               PTABELA3 NUMBER(18,6)                                  Preço tabela 3            OPERACIONAL                        —
PCPRECO               PTABELA4 NUMBER(18,6)                                  Preço tabela 4            OPERACIONAL                        —
PCPRECO               PTABELA5 NUMBER(18,6)                                  Preço tabela 5            OPERACIONAL                        —
PCPRECO               PTABELA6 NUMBER(18,6)                                  Preço tabela 6            OPERACIONAL                        —
PCPRECO               PTABELA7 NUMBER(18,6)                                  Preço tabela 7            OPERACIONAL                        —
PCPRECO        PERDESCMAXIDEAL NUMBER(10,2)                   % DESCONTO MAXIMO IDEAL VENDA            OPERACIONAL                        —
PCPRECO     PERDESCMAXIDEALANT NUMBER(10,2)          % DESCONTO MAXIMO IDEAL VENDA ANTERIOR            OPERACIONAL                        —
PCPRECO       PERCCOMGARANTIDA NUMBER(10,2)                            % COMISSAO GARANTIDA            OPERACIONAL                        —
PCPRECO    PERCCOMGARANTIDAANT NUMBER(10,2)                   % COMISSAO GARANTIDA ANTERIOR            OPERACIONAL                        —
PCPRECO       PERDESCMAXAVISTA NUMBER(10,2)                  % DESCONTO MÁXIMO VENDA AVISTA            OPERACIONAL                        —
PCPRECO    PERDESCMAXAVISTAANT NUMBER(10,2)         % DESCONTO MÁXIMO VENDA AVISTA ANTERIOR            OPERACIONAL                        —
PCPRECO     PERDESCMAXPOSSIVEL NUMBER(10,2)                      % DESCONTO MÁXIMO POSSÍVEL            OPERACIONAL                        —
PCPRECO  PERDESCMAXPOSSIVELANT NUMBER(10,2)             % DESCONTO MÁXIMO POSSÍVEL ANTERIOR            OPERACIONAL                        —
PCPRECO            PTABELAATAC NUMBER(18,6)                            Preço futuro atacado            OPERACIONAL                        —
PCPRECO         PTABELAATACANT NUMBER(18,6)                   Preço futuro atacado anterior            OPERACIONAL                        —
PCPRECO              PVENDAWEB NUMBER(18,6)                                 Preço venda web            OPERACIONAL                        —
PCPRECO           PVENDAWEBANT NUMBER(18,6)                        Preço venda web anterior            OPERACIONAL                        —
PCPRECO             PTABELAWEB NUMBER(18,6)                                Preço futuro web            OPERACIONAL                        —
PCPRECO          PTABELAWEBANT NUMBER(18,6)                       Preço futuro web anterior            OPERACIONAL                        —
PCPRECO             POFERTAWEB NUMBER(18,6)                                Preço oferta web            OPERACIONAL                        —
PCPRECO          POFERTAWEBANT NUMBER(18,6)                       Preço oferta web anterior            OPERACIONAL                        —
PCPRECO         DTOFERTAWEBINI         DATE                          Data inicio oferta web            OPERACIONAL                        —
PCPRECO         DTOFERTAWEBFIM         DATE                             Data fim oferta web            OPERACIONAL                        —
PCPRECO             PERDESCFOB  NUMBER(5,2)            Percentual de desconto do frete fob.            OPERACIONAL                        —
PCPRECO          PERDESCFOBANT  NUMBER(5,2)   Percentual de desconto do frete fob anterior.            OPERACIONAL                        —
PCPRECO          CUSTOPRECIFIC NUMBER(18,6)                Custo utilizado na precificação.            OPERACIONAL                        —
PCPRECO       CUSTOPRECIFICTAB NUMBER(18,6)            Custo utilizado na precificação tab.            OPERACIONAL                        —
PCPRECO       CUSTOPRECIFICANT NUMBER(18,6)       Custo utilizado na precificação anterior.            OPERACIONAL                        —
PCPRECO    CUSTOPRECIFICTABANT NUMBER(18,6)   Custo utilizado na precificação tab anterior.            OPERACIONAL                        —
PCPRECO            VLULTENTMES NUMBER(18,6)                Média do valor da última entrada            OPERACIONAL                        —
PCPRECO               DTCANCEL         DATE                      Data de exclusão da oferta            OPERACIONAL                        —
PCPRECO              CODOFERTA  NUMBER(5,0)                                Número da oferta            OPERACIONAL                        —
PCPRECO        PRECOMINITABANT NUMBER(18,6)                 Preço mínimo de tabela anterior            OPERACIONAL                        —
PCPRECO      PRECOMINITABATUAL NUMBER(18,6)                    Preço mínimo de tabela atual            OPERACIONAL                        —
PCPRECO     JUSTIFICATIVAPRECO VARCHAR2(50)             JUSTIFICATIVA DE ALTERACAO DE PRECO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*