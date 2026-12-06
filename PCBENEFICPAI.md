# 📊 Tabela: PCBENEFICPAI

### Estrutura de Colunas e Restrições

      Tabela                   Coluna Tipo/Tamanho                                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBENEFICPAI                   NUMPED NUMBER(10,0)                                                                 Número do pedido de produto acabado    CHAVE PRIMÁRIA (PK)               PCBENEFICPAC
PCBENEFICPAI                  CODPROD NUMBER(10,0)                                                                           Código do produto acabado    CHAVE PRIMÁRIA (PK)                   PCPRODUT
PCBENEFICPAI                   NUMSEQ  NUMBER(5,0)                                                                         Número sequencial dos itens    CHAVE PRIMÁRIA (PK)                        —
PCBENEFICPAI              QTAPRODUZIR NUMBER(18,6)                                                                   Quantidade de produtos a produzir            OPERACIONAL                        —
PCBENEFICPAI             CUSTOUNIDADE NUMBER(18,6)                                                                    Preço base da unidade do produto            OPERACIONAL                        —
PCBENEFICPAI              QTPRODUZIDA NUMBER(18,6)                                                                  Quantidade já produzida do produto            OPERACIONAL                        —
PCBENEFICPAI               VLDESCONTO NUMBER(18,6)                                                                         Valor do desconto comercial            OPERACIONAL                        —
PCBENEFICPAI             PERCDESCONTO NUMBER(12,4)                                                                    Percentual do desconto comercial            OPERACIONAL                        —
PCBENEFICPAI                VLSUFRAMA NUMBER(18,6)                                                                                    Valor do suframa            OPERACIONAL                        —
PCBENEFICPAI              PERCSUFRAMA NUMBER(12,4)                                                                               Percentual do suframa            OPERACIONAL                        —
PCBENEFICPAI                  VLFRETE NUMBER(18,6)                                                                                      Valor do frete            OPERACIONAL                        —
PCBENEFICPAI                PERCFRETE NUMBER(12,4)                                                                                 Percentual do frete            OPERACIONAL                        —
PCBENEFICPAI                  BASEIPI NUMBER(18,6)                                                                                         Base do ipi            OPERACIONAL                        —
PCBENEFICPAI                  VLIPIKG NUMBER(18,6)                                                                               Valor do ipi por kilo            OPERACIONAL                        —
PCBENEFICPAI                    VLIPI NUMBER(18,6)                                                                                        Valor do ipi            OPERACIONAL                        —
PCBENEFICPAI                  PERCIPI NUMBER(12,4)                                                                                   Percentual do ipi            OPERACIONAL                        —
PCBENEFICPAI                 VLSEGURO NUMBER(18,6)                                                                                     Valor do seguro            OPERACIONAL                        —
PCBENEFICPAI               PERCSEGURO NUMBER(12,4)                                                                                Percentual do seguro            OPERACIONAL                        —
PCBENEFICPAI           VLDESPDENTRONF NUMBER(18,6)                                                                   Valor das despesas dentro da nota            OPERACIONAL                        —
PCBENEFICPAI         PERCDESPDENTRONF NUMBER(12,4)                                                              Percentual das despesas dentro da nota            OPERACIONAL                        —
PCBENEFICPAI                   BASEST NUMBER(18,6)                                                                                       Base do st nf            OPERACIONAL                        —
PCBENEFICPAI                     VLST NUMBER(18,6)                                                                                      Valor do st nf            OPERACIONAL                        —
PCBENEFICPAI                   PERCST NUMBER(12,4)                                                                                 Percentual do st nf            OPERACIONAL                        —
PCBENEFICPAI               TIPOCALCST  VARCHAR2(1)                                                                               Tipo de calculo do st            OPERACIONAL                        —
PCBENEFICPAI        APLICPERCIVAPAUTA  VARCHAR2(1)                                        Determina se o valor de iva será agregado no valor da pauta.            OPERACIONAL                        —
PCBENEFICPAI      APLICREDBASEIVAPLIQ  VARCHAR2(1)                                                              Aplicar redução base iva preço líquido            OPERACIONAL                        —
PCBENEFICPAI             USAPMCBASEST  VARCHAR2(1)                                                                           Indica se usa PMC base st            OPERACIONAL                        —
PCBENEFICPAI                  VLPAUTA NUMBER(18,6)                                                                                Valor da pauta de st            OPERACIONAL                        —
PCBENEFICPAI              PERCALIQINT NUMBER(12,4)                                                                              Alíquota interna do st            OPERACIONAL                        —
PCBENEFICPAI              PERCALIQEXT NUMBER(12,4)                                                                              Alíquota externa do st            OPERACIONAL                        —
PCBENEFICPAI                  PERCIVA NUMBER(12,4)                                                                                     Alíquota de iva            OPERACIONAL                        —
PCBENEFICPAI              PERCMVAORIG NUMBER(12,4)                                                                            Alíquota de iva original            OPERACIONAL                        —
PCBENEFICPAI       PERCCARGATRIBMEDIA NUMBER(12,4) Percentual de carga tributária média, utilizado no SEFAZ MT para calculo da substituição tributária            OPERACIONAL                        —
PCBENEFICPAI               REDBASEIVA NUMBER(12,4)                                                                          Alíquota de redução do iva            OPERACIONAL                        —
PCBENEFICPAI           REDBASEALIQEXT NUMBER(12,4)                                                             Alíquota de redução da alíquota externa            OPERACIONAL                        —
PCBENEFICPAI          PERCALIQEXTGUIA NUMBER(12,4)                                                                               Alíquota externa guia            OPERACIONAL                        —
PCBENEFICPAI       PERCICMSFRETEFOBST NUMBER(12,4)                                                                          Alíquota de icms frete fob            OPERACIONAL                        —
PCBENEFICPAI          VLADICIONALBCST NUMBER(18,6)                                                                  Valor adicional base de calculo st            OPERACIONAL                        —
PCBENEFICPAI               PERCREDPMC NUMBER(12,4)                                                                          Alíquota de redução do pmc            OPERACIONAL                        —
PCBENEFICPAI           PRECOMAXCONSUM NUMBER(18,6)                                                                 Indica o preço máximo ao consumidor            OPERACIONAL                        —
PCBENEFICPAI                PAUTAICMS NUMBER(18,6)                                                                              Valor da pauta de icms            OPERACIONAL                        —
PCBENEFICPAI                 BASEICMS NUMBER(18,6)                                                                                        Base do icms            OPERACIONAL                        —
PCBENEFICPAI                   VLICMS NUMBER(18,6)                                                                                       Valor do icms            OPERACIONAL                        —
PCBENEFICPAI                 ALIQICMS NUMBER(12,4)                                                                                    Alíquota de icms            OPERACIONAL                        —
PCBENEFICPAI              ALIQICMSRED NUMBER(12,4)                                                                         Alíquota de redução do icms            OPERACIONAL                        —
PCBENEFICPAI               VLCREDICMS NUMBER(18,6)                                                                            Valor do crédito de icms            OPERACIONAL                        —
PCBENEFICPAI              PERCREDICMS NUMBER(12,4)                                                                       Percentual do crédito de icms            OPERACIONAL                        —
PCBENEFICPAI               VLPAUTAIPI NUMBER(18,6)                                                                               Valor da pauta de ipi            OPERACIONAL                        —
PCBENEFICPAI        BASECREDPRESUMIDO NUMBER(18,6)                                                                   Base do crédito presumido de icms            OPERACIONAL                        —
PCBENEFICPAI     PERCCREDICMPRESUMIDO NUMBER(12,4)                                                                     Percentual do crédido presumido            OPERACIONAL                        —
PCBENEFICPAI          VLCREDPRESUMIDO NUMBER(18,6)                                                                          Valor do crédito presumido            OPERACIONAL                        —
PCBENEFICPAI            VLDESCICMSDIF NUMBER(18,6)                                                                              Valor do icms diferido            OPERACIONAL                        —
PCBENEFICPAI          PERCDESCICMSDIF NUMBER(12,4)                                                                         Percentual do icms diferido            OPERACIONAL                        —
PCBENEFICPAI GERABASEPISCOFINSSEMALIQ  VARCHAR2(1)                                                      Indica se gera base de pis/cofins sem alíquota            OPERACIONAL                        —
PCBENEFICPAI         VLPAUTAPISCOFINS NUMBER(18,6)                                                                        Valor da pauta de pis/cofins            OPERACIONAL                        —
PCBENEFICPAI                VLCREDPIS NUMBER(18,6)                                                                             Valor do crédito de pis            OPERACIONAL                        —
PCBENEFICPAI             VLCREDCOFINS NUMBER(18,6)                                                                          Valor do crédito de cofins            OPERACIONAL                        —
PCBENEFICPAI                   PERPIS NUMBER(12,4)                                                                          Alíquota de crédito de pis            OPERACIONAL                        —
PCBENEFICPAI                PERCOFINS NUMBER(12,4)                                                                       Alíquota de crédito de cofins            OPERACIONAL                        —
PCBENEFICPAI          VLBASEPISCOFINS NUMBER(18,6)                                                                                  Base de pis/cofins            OPERACIONAL                        —
PCBENEFICPAI      CODSITTRIBPISCOFINS  NUMBER(3,0)                                                                            Código cst de pis/cofins            OPERACIONAL                        —
PCBENEFICPAI          PRECOMERCADORIA NUMBER(18,6)                                                                                 Preço da mercadoria            OPERACIONAL                        —
PCBENEFICPAI                CODFISCAL NUMBER(10,0)                                                                            Código fiscal do produto            OPERACIONAL                        —
PCBENEFICPAI                SITTRIBUT  VARCHAR2(3)                                                                      Situação tributária do produto            OPERACIONAL                        —
PCBENEFICPAI              CALCCREDIPI  VARCHAR2(1)                                                         Indica se deduz o crédito de ipi no produto            OPERACIONAL                        —
PCBENEFICPAI             ORIGMERCTRIB  VARCHAR2(1)                                                                      Código da origem da mercadoria            OPERACIONAL                        —
PCBENEFICPAI  CODMOTIVOICMSDESONERADO  VARCHAR2(2)                                                                   Código do motivo desoneração icms            OPERACIONAL                        —
PCBENEFICPAI        VLICMSDESONERACAO NUMBER(18,6)                                                                            Valor do icms desonerado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*