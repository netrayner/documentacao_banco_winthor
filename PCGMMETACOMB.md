# 📊 Tabela: PCGMMETACOMB

### Estrutura de Colunas e Restrições

      Tabela                Coluna   Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGMMETACOMB                  DATA           DATE                             Data da meta    CHAVE PRIMÁRIA (PK)                        —
PCGMMETACOMB         CODCOMBINACAO   NUMBER(10,0)                     Código da combinação    CHAVE PRIMÁRIA (PK)             PCGMCOMBINACAO
PCGMMETACOMB               CODMETA   NUMBER(10,0)                           Código da meta    CHAVE PRIMÁRIA (PK)                   PCGMMETA
PCGMMETACOMB           CODTIPOMETA   NUMBER(10,0)                   Código do tipo de meta            OPERACIONAL                        —
PCGMMETACOMB          CODINDICADOR   NUMBER(10,0)                      Código do indicador            OPERACIONAL                        —
PCGMMETACOMB                 VALOR   NUMBER(12,2)                           Valor previsto            OPERACIONAL                        —
PCGMMETACOMB          DTFECHAMENTO           DATE               Data do fechamento da meta            OPERACIONAL                        —
PCGMMETACOMB           DTPREMIACAO           DATE Data do fechamento da apuração do prêmio            OPERACIONAL                        —
PCGMMETACOMB             REALIZADO   NUMBER(15,2)                          Valor realizado            OPERACIONAL                        —
PCGMMETACOMB            VLCOMISSAO   NUMBER(16,6)          Valor da comissão por indicador            OPERACIONAL                        —
PCGMMETACOMB            VLFATURADO   NUMBER(15,2)             Valor faturado por indicador            OPERACIONAL                        —
PCGMMETACOMB           ITEMNOVOADD    VARCHAR2(1)      Se novo item será adicionado a meta            OPERACIONAL                        —
PCGMMETACOMB         DTITEMNOVOADD           DATE              Data da adição do item novo            OPERACIONAL                        —
PCGMMETACOMB      NOMECOMBENTIDADE VARCHAR2(1000)   Nome da combinação da entidade da meta            OPERACIONAL                        —
PCGMMETACOMB          PERCATINGIDO   NUMBER(15,2)                      Percentual atingido            OPERACIONAL                        —
PCGMMETACOMB          PERCOMPORIND   NUMBER(15,2)     Percentual de comissão por indicador            OPERACIONAL                        —
PCGMMETACOMB              FAIXAINI    NUMBER(8,2)                            Faixa inicial            OPERACIONAL                        —
PCGMMETACOMB              FAIXAFIM    NUMBER(8,2)                              Faixa final            OPERACIONAL                        —
PCGMMETACOMB              SUBTOTAL   NUMBER(15,2)              Valor subtotal do indicador            OPERACIONAL                        —
PCGMMETACOMB PERCPESOINDNIVELATING   NUMBER(15,2)     Percentual do peso do nivel atingido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*