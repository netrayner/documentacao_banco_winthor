# 📊 Tabela: PCPRODSIMIL

### Estrutura de Colunas e Restrições

     Tabela      Coluna   Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODSIMIL     CODPROD    NUMBER(6,0)                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRODSIMIL    CODSIMIL    NUMBER(6,0)                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRODSIMIL CODFUNCLANC    NUMBER(8,0)                                                  Sem descrição            OPERACIONAL                        —
PCPRODSIMIL      DTLANC           DATE                                                  Sem descrição            OPERACIONAL                        —
PCPRODSIMIL    TIPOPROD    VARCHAR2(1)                            Indica o tipo do produto.            OPERACIONAL                        —
PCPRODSIMIL  PRIORIDADE    NUMBER(4,0)                        Indica a ordem de prioridade.            OPERACIONAL                        —
PCPRODSIMIL   TIPOTROCA    VARCHAR2(1)   Indica o tipo de troca na substituição automática.            OPERACIONAL                        —
PCPRODSIMIL  OBSERVACAO VARCHAR2(2000) Observação no momento de relacionar produto similar.            OPERACIONAL                        —
PCPRODSIMIL  DTMXSALTER           DATE                                                  Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*