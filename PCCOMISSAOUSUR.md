# 📊 Tabela: PCCOMISSAOUSUR

### Estrutura de Colunas e Restrições

        Tabela       Coluna Tipo/Tamanho                                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMISSAOUSUR      CODUSUR  NUMBER(4,0)                                                                                    Sem descrição            OPERACIONAL                        —
PCCOMISSAOUSUR  PERCDESCINI NUMBER(18,6)                                                                                    Sem descrição            OPERACIONAL                        —
PCCOMISSAOUSUR  PERCDESCFIM NUMBER(18,6)                                                                                    Sem descrição            OPERACIONAL                        —
PCCOMISSAOUSUR       PERCOM  NUMBER(8,4)                                                                                    Sem descrição            OPERACIONAL                        —
PCCOMISSAOUSUR     CODFAIXA  NUMBER(8,0)                                                                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSAOUSUR TIPOCOMISSAO  VARCHAR2(1)                               Indica o tipo da comissão: D de Desconto ou V de Valor.             OPERACIONAL                        —
PCCOMISSAOUSUR         TIPO  VARCHAR2(2) Indica o tipo da comissão por RCA: R-RCA, RD-RCA/Depto, RS-RCA/Seção, RP-RCA/Produto.             OPERACIONAL                        —
PCCOMISSAOUSUR      CODEPTO  NUMBER(6,0)                                                      Indica o código do departamento.             OPERACIONAL                        —
PCCOMISSAOUSUR       CODSEC  NUMBER(6,0)                                                             Indica o código da seção.             OPERACIONAL                        —
PCCOMISSAOUSUR      CODPROD  NUMBER(6,0)                                                           Indica o código do produto.             OPERACIONAL                        —
PCCOMISSAOUSUR   DTMXSALTER         DATE                                                                                    Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*