# 📊 Tabela: PCBENEFICMPI

### Estrutura de Colunas e Restrições

      Tabela                   Coluna Tipo/Tamanho                                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBENEFICMPI                   NUMPED NUMBER(10,0)                                                                   Número do pedido de materia prima    CHAVE PRIMÁRIA (PK)               PCBENEFICMPC
PCBENEFICMPI                  CODPROD NUMBER(10,0)                                                                             Código da materia prima    CHAVE PRIMÁRIA (PK)                        —
PCBENEFICMPI                   NUMSEQ  NUMBER(5,0)                                                                         Número sequencial dos itens    CHAVE PRIMÁRIA (PK)                        —
PCBENEFICMPI           QTMATERIAPRIMA NUMBER(18,6)                                                                            Quantidade materia prima            OPERACIONAL                        —
PCBENEFICMPI                PRECOBASE NUMBER(18,6)                                                                    Preço base da unidade do produto            OPERACIONAL                        —
PCBENEFICMPI               VLDESCONTO NUMBER(18,6)                                                                         Valor do desconto comercial            OPERACIONAL                        —
PCBENEFICMPI             PERCDESCONTO NUMBER(12,4)                                                                    Percentual do desconto comercial            OPERACIONAL                        —
PCBENEFICMPI                VLSUFRAMA NUMBER(18,6)                                                                                    Valor do suframa            OPERACIONAL                        —
PCBENEFICMPI              PERCSUFRAMA NUMBER(12,4)                                                                               Percentual do suframa            OPERACIONAL                        —
PCBENEFICMPI                  VLFRETE NUMBER(18,6)                                                                                      Valor do frete            OPERACIONAL                        —
PCBENEFICMPI                PERCFRETE NUMBER(12,4)                                                                                 Percentual do frete            OPERACIONAL                        —
PCBENEFICMPI                  BASEIPI NUMBER(18,6)                                                                                         Base do ipi            OPERACIONAL                        —
PCBENEFICMPI                  VLIPIKG NUMBER(18,6)                                                                               Valor do ipi por kilo            OPERACIONAL                        —
PCBENEFICMPI                    VLIPI NUMBER(18,6)                                                                                        Valor do ipi            OPERACIONAL                        —
PCBENEFICMPI                  PERCIPI NUMBER(12,4)                                                                                   Percentual do ipi            OPERACIONAL                        —
PCBENEFICMPI                 VLSEGURO NUMBER(18,6)                                                                                     Valor do seguro            OPERACIONAL                        —
PCBENEFICMPI               PERCSEGURO NUMBER(12,4)                                                                                Percentual do seguro            OPERACIONAL                        —
PCBENEFICMPI           VLDESPDENTRONF NUMBER(18,6)                                                                   Valor das despesas dentro da nota            OPERACIONAL                        —
PCBENEFICMPI         PERCDESPDENTRONF NUMBER(12,4)                                                              Percentual das despesas dentro da nota            OPERACIONAL                        —
PCBENEFICMPI                   BASEST NUMBER(18,6)                                                                                       Base do st nf            OPERACIONAL                        —
PCBENEFICMPI                     VLST NUMBER(18,6)                                                                                      Valor do st nf            OPERACIONAL                        —
PCBENEFICMPI                   PERCST NUMBER(12,4)                                                                                 Percentual do st nf            OPERACIONAL                        —
PCBENEFICMPI               TIPOCALCST  VARCHAR2(1)                                                                               Tipo de calculo do st            OPERACIONAL                        —
PCBENEFICMPI        APLICPERCIVAPAUTA  VARCHAR2(1)                                        Determina se o valor de iva será agregado no valor da pauta.            OPERACIONAL                        —
PCBENEFICMPI      APLICREDBASEIVAPLIQ  VARCHAR2(1)                                                              Aplicar redução base iva preço líquido            OPERACIONAL                        —
PCBENEFICMPI             USAPMCBASEST  VARCHAR2(1)                                                                           Indica se usa PMC base st            OPERACIONAL                        —
PCBENEFICMPI                  VLPAUTA NUMBER(18,6)                                                                                Valor da pauta de st            OPERACIONAL                        —
PCBENEFICMPI              PERCALIQINT NUMBER(12,4)                                                                              Alíquota interna do st            OPERACIONAL                        —
PCBENEFICMPI              PERCALIQEXT NUMBER(12,4)                                                                              Alíquota externa do st            OPERACIONAL                        —
PCBENEFICMPI                  PERCIVA NUMBER(12,4)                                                                                     Alíquota de iva            OPERACIONAL                        —
PCBENEFICMPI              PERCMVAORIG NUMBER(12,4)                                                                            Alíquota de iva original            OPERACIONAL                        —
PCBENEFICMPI       PERCCARGATRIBMEDIA NUMBER(12,4) Percentual de carga tributária média, utilizado no SEFAZ MT para calculo da substituição tributária            OPERACIONAL                        —
PCBENEFICMPI               REDBASEIVA NUMBER(12,4)                                                                          Alíquota de redução do iva            OPERACIONAL                        —
PCBENEFICMPI           REDBASEALIQEXT NUMBER(12,4)                                                             Alíquota de redução da alíquota externa            OPERACIONAL                        —
PCBENEFICMPI          PERCALIQEXTGUIA NUMBER(12,4)                                                                               Alíquota externa guia            OPERACIONAL                        —
PCBENEFICMPI       PERCICMSFRETEFOBST NUMBER(12,4)                                                                          Alíquota de icms frete fob            OPERACIONAL                        —
PCBENEFICMPI          VLADICIONALBCST NUMBER(18,6)                                                                  Valor adicional base de calculo st            OPERACIONAL                        —
PCBENEFICMPI               PERCREDPMC NUMBER(12,4)                                                                          Alíquota de redução do pmc            OPERACIONAL                        —
PCBENEFICMPI           PRECOMAXCONSUM NUMBER(18,6)                                                                 Indica o preço máximo ao consumidor            OPERACIONAL                        —
PCBENEFICMPI                PAUTAICMS NUMBER(18,6)                                                                              Valor da pauta de icms            OPERACIONAL                        —
PCBENEFICMPI                 BASEICMS NUMBER(18,6)                                                                                        Base do icms            OPERACIONAL                        —
PCBENEFICMPI                   VLICMS NUMBER(18,6)                                                                                       Valor do icms            OPERACIONAL                        —
PCBENEFICMPI                 ALIQICMS NUMBER(12,4)                                                                                    Alíquota de icms            OPERACIONAL                        —
PCBENEFICMPI              ALIQICMSRED NUMBER(12,4)                                                                         Alíquota de redução do icms            OPERACIONAL                        —
PCBENEFICMPI               VLCREDICMS NUMBER(18,6)                                                                            Valor do crédito de icms            OPERACIONAL                        —
PCBENEFICMPI              PERCREDICMS NUMBER(12,4)                                                                       Percentual do crédito de icms            OPERACIONAL                        —
PCBENEFICMPI               VLPAUTAIPI NUMBER(18,6)                                                                               Valor da pauta de ipi            OPERACIONAL                        —
PCBENEFICMPI        BASECREDPRESUMIDO NUMBER(18,6)                                                                   Base do crédito presumido de icms            OPERACIONAL                        —
PCBENEFICMPI     PERCCREDICMPRESUMIDO NUMBER(12,4)                                                                     Percentual do crédido presumido            OPERACIONAL                        —
PCBENEFICMPI          VLCREDPRESUMIDO NUMBER(18,6)                                                                          Valor do crédito presumido            OPERACIONAL                        —
PCBENEFICMPI            VLDESCICMSDIF NUMBER(12,4)                                                                             Valor do icms diferido.            OPERACIONAL                        —
PCBENEFICMPI          PERCDESCICMSDIF NUMBER(12,4)                                                                         Percentual do icms diferido            OPERACIONAL                        —
PCBENEFICMPI GERABASEPISCOFINSSEMALIQ  VARCHAR2(1)                                                      Indica se gera base de pis/cofins sem alíquota            OPERACIONAL                        —
PCBENEFICMPI         VLPAUTAPISCOFINS NUMBER(18,6)                                                                        Valor da pauta de pis/cofins            OPERACIONAL                        —
PCBENEFICMPI                VLCREDPIS NUMBER(18,6)                                                                             Valor do crédito de pis            OPERACIONAL                        —
PCBENEFICMPI             VLCREDCOFINS NUMBER(18,6)                                                                          Valor do crédito de cofins            OPERACIONAL                        —
PCBENEFICMPI                   PERPIS NUMBER(12,4)                                                                          Alíquota de crédito de pis            OPERACIONAL                        —
PCBENEFICMPI                PERCOFINS NUMBER(12,4)                                                                       Alíquota de crédito de cofins            OPERACIONAL                        —
PCBENEFICMPI          VLBASEPISCOFINS NUMBER(18,6)                                                                                  Base de pis/cofins            OPERACIONAL                        —
PCBENEFICMPI      CODSITTRIBPISCOFINS  NUMBER(3,0)                                                                           Código cst de pis/cofins'            OPERACIONAL                        —
PCBENEFICMPI          PRECOMERCADORIA NUMBER(18,6)                                                                                 Preço da mercadoria            OPERACIONAL                        —
PCBENEFICMPI                CODFISCAL NUMBER(10,0)                                                                            Código fiscal do produto            OPERACIONAL                        —
PCBENEFICMPI                SITTRIBUT  VARCHAR2(3)                                                                      Situação tributária do produto            OPERACIONAL                        —
PCBENEFICMPI              CALCCREDIPI  VARCHAR2(1)                                                         Indica se deduz o crédito de ipi no produto            OPERACIONAL                        —
PCBENEFICMPI             ORIGMERCTRIB  VARCHAR2(1)                                                                      Código da origem da mercadoria            OPERACIONAL                        —
PCBENEFICMPI  CODMOTIVOICMSDESONERADO  VARCHAR2(2)                                                                   Código do motivo desoneração icms            OPERACIONAL                        —
PCBENEFICMPI        VLICMSDESONERACAO NUMBER(18,6)                                                                            Valor do icms desonerado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*