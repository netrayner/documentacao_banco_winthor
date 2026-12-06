# 📊 Tabela: PCTEMP_ENTRADA_ESTOQUE

### Estrutura de Colunas e Restrições

                Tabela      Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTEMP_ENTRADA_ESTOQUE NUMTRANSENT NUMBER(10,0)    Núm. Transação da entrada    CHAVE PRIMÁRIA (PK)                        —
PCTEMP_ENTRADA_ESTOQUE     CODPROD  NUMBER(6,0) Código do produto de entrada    CHAVE PRIMÁRIA (PK)                        —
PCTEMP_ENTRADA_ESTOQUE      QTCONT NUMBER(20,6)       Quantidade considerada            OPERACIONAL                        —
PCTEMP_ENTRADA_ESTOQUE       GERAR  VARCHAR2(1)                          Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*