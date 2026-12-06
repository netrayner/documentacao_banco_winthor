# 📊 Tabela: PCPAIS

### Estrutura de Colunas e Restrições

Tabela      Coluna Tipo/Tamanho      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPAIS     CODPAIS  NUMBER(6,0)                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPAIS   DESCRICAO VARCHAR2(60)                      Sem descrição            OPERACIONAL                        —
PCPAIS CODSISCOMEX NUMBER(10,0) Código SISCOMEX do país.            OPERACIONAL                        —
PCPAIS CODESTADUAL  NUMBER(6,0)         Código estadual.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*