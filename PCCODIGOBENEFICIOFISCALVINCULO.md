# 📊 Tabela: PCCODIGOBENEFICIOFISCALVINCULO

### Estrutura de Colunas e Restrições

                        Tabela                   Coluna  Tipo/Tamanho                                                                                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCODIGOBENEFICIOFISCALVINCULO    TIPOTRIBUTACAOENTRADA   VARCHAR2(1)                                                      Tipo de tributação determinado na 132, parametro 1533 - Tipo Tributação de Entrada            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO          NATUREZAVINCULO   VARCHAR2(1)                                                                                 Identifica a natureza do vinculo S = Saída, E = Entrada            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO        TIPOCLIENTEFORNEC  VARCHAR2(10)                                                            Identifica o tipo do cliente para Saída e o tipo do Fornecedor para Entrada.            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO                CODFILIAL   VARCHAR2(2) Identifica o código da filial de destino - Utilizado para o tipo de tributação (NCM / Figura Tributaria e  Produto / figura tributária)            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO                  CODPROD   NUMBER(6,0)                                                                                                      Identificação do código do produto            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO          CODIGOBENEFICIO  VARCHAR2(10)                                                                                             Identificação do código do benefício fiscal            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO         FIGURATRIBUTARIA   NUMBER(8,0)                                                                                                      Identificação da figura tributária            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO                 UFORIGEM   VARCHAR2(2)                                                                                                           Identificação da uf de origem            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO                UFDESTINO   VARCHAR2(2)                                                                                                          identificação da uf de destino            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO                      NCM  VARCHAR2(20)                                                                                                                    Identificação do NCM            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO                CODFISCAL   NUMBER(8,0)                                                                                                   Código Fiscal de Operação e Prestaçáo            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO                SITTRIBUT   VARCHAR2(3)                                                                                                             Situação Tributária do ICMS            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO CODBENEFICIOFISCALCOMPLE VARCHAR2(100)                                                                                                 Código de beneficio fiscal complementar            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO                DTALTERC5  TIMESTAMP(6)                                                                                                              Data alteração do registro            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO                CBENEFRBC  VARCHAR2(10)                                                                                                          Código de Benefício Fiscal RBC            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO            DTVIGENCIAINI          DATE                                                                                                                Data inicial de vigência            OPERACIONAL                        —
PCCODIGOBENEFICIOFISCALVINCULO            DTVIGENCIAFIM          DATE                                                                                                                  Data final da Vigência            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*