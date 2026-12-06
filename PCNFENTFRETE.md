# 📊 Tabela: PCNFENTFRETE

### Estrutura de Colunas e Restrições

      Tabela                       Coluna Tipo/Tamanho                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFENTFRETE                  NUMTRANSENT NUMBER(10,0)                                                 Número de transação de entrada.            OPERACIONAL                        —
PCNFENTFRETE                NUMTRANSENTNF NUMBER(10,0)                                  Número de transação de entrada da nota fiscal.            OPERACIONAL                        —
PCNFENTFRETE                      NUMNOTA NUMBER(10,0)                                                                 Número da nota.            OPERACIONAL                        —
PCNFENTFRETE                        SERIE  VARCHAR2(3)                                                                          Série.            OPERACIONAL                        —
PCNFENTFRETE                    VLTOTALNF NUMBER(12,2)                                                                  Valor da nota.            OPERACIONAL                        —
PCNFENTFRETE                 VLTOTALFRETE NUMBER(12,2)                                                           Valor total do frete.            OPERACIONAL                        —
PCNFENTFRETE                    CODROTINA VARCHAR2(40)                                                                         Rotina.            OPERACIONAL                        —
PCNFENTFRETE                    PESOFRETE NUMBER(18,6)                                                         Indica o peso do frete.            OPERACIONAL                        —
PCNFENTFRETE                   VLTOTALIPI NUMBER(18,6) Valor total do IPI de todas as notas fiscais que compõe o conhecimento de frete            OPERACIONAL                        —
PCNFENTFRETE                    CODFORNEC  NUMBER(6,0) Valor total do IPI de todas as notas fiscais que compõe o conhecimento de frete            OPERACIONAL                        —
PCNFENTFRETE      CALCICMSFRETEFOBCSTPROD  VARCHAR2(1)                                                              CST ICMS Frete FOB            OPERACIONAL                        —
PCNFENTFRETE CALCPISCOFINSFRETEFOBCSTPROD  VARCHAR2(1)                                                        CST PIS/COFINS Frete FOB            OPERACIONAL                        —
PCNFENTFRETE                      CODCONT NUMBER(10,0)                                            Código conta de Frete FOB/NF Serviço            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*