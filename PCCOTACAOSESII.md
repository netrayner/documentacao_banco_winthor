# 📊 Tabela: PCCOTACAOSESII

### Estrutura de Colunas e Restrições

        Tabela       Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOTACAOSESII   CODCOTACAO NUMBER(10,0)           Código da cotação.    CHAVE PRIMÁRIA (PK)              PCCOTACAOSESI
PCCOTACAOSESII     CODBARRA NUMBER(14,0)    Código de barras do item.            OPERACIONAL                        —
PCCOTACAOSESII         QTDE NUMBER(10,3)        Qtde item na cotação.            OPERACIONAL                        —
PCCOTACAOSESII      CODPROD  NUMBER(6,0)           Codigo do produto.    CHAVE PRIMÁRIA (PK)                        —
PCCOTACAOSESII VLREFERENCIA NUMBER(10,2) Valor de referência do item.            OPERACIONAL                        —
PCCOTACAOSESII    VLCOTACAO NUMBER(10,2)    Valor de cotação do item.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*