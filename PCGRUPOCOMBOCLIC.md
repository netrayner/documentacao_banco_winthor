# 📊 Tabela: PCGRUPOCOMBOCLIC

### Estrutura de Colunas e Restrições

          Tabela     Coluna  Tipo/Tamanho                                                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGRUPOCOMBOCLIC     CODIGO  NUMBER(10,0)                                                                                 Codigo sequencial    CHAVE PRIMÁRIA (PK)                        —
PCGRUPOCOMBOCLIC       TIPO   VARCHAR2(1)                                                               Defini se o tipo da campanha L OU C            OPERACIONAL                        —
PCGRUPOCOMBOCLIC    DATAINI          DATE                                                                          Data inicial da vigência            OPERACIONAL                        —
PCGRUPOCOMBOCLIC    DATAFIM          DATE                                                                            Data final da vigência            OPERACIONAL                        —
PCGRUPOCOMBOCLIC  CODFILIAL   VARCHAR2(2)                                                                      Codigo da filial da campanha            OPERACIONAL                        —
PCGRUPOCOMBOCLIC  DESCRICAO VARCHAR2(400)                                                                             Descroção da campanha            OPERACIONAL                        —
PCGRUPOCOMBOCLIC QTMINCOMBO   NUMBER(6,0) Indica a quantidade mínima de combos que devem ser vendidos para a campanha poder ser contemplada            OPERACIONAL                        —
PCGRUPOCOMBOCLIC DTMXSALTER          DATE                                                                                               Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*