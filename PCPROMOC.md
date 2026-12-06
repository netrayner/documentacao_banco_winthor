# 📊 Tabela: PCPROMOC

### Estrutura de Colunas e Restrições

  Tabela                 Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPROMOC            CODPROMOCAO   NUMBER(6,0)                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPROMOC               DTINICIO          DATE                                         Sem descrição            OPERACIONAL                        —
PCPROMOC                  DTFIM          DATE                                         Sem descrição            OPERACIONAL                        —
PCPROMOC              DESCRICAO  VARCHAR2(60)                                         Sem descrição            OPERACIONAL                        —
PCPROMOC  QTPONTOSNOVOSCLIENTES   NUMBER(8,2)                                         Sem descrição            OPERACIONAL                        —
PCPROMOC        MULTIPONTOSMETA   VARCHAR2(1)                                         Sem descrição            OPERACIONAL                        —
PCPROMOC APLICARCAMPANHAFAMILIA   VARCHAR2(1)                                         Sem descrição            OPERACIONAL                        —
PCPROMOC            METODOLOGIA VARCHAR2(500)                                         Sem descrição            OPERACIONAL                        —
PCPROMOC               QTMIXMIN   NUMBER(8,0) Quantidade minima de itens do MIX incluído.            OPERACIONAL                        —
PCPROMOC             DTMXSALTER          DATE                                         Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*