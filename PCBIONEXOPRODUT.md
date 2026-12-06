# 📊 Tabela: PCBIONEXOPRODUT

### Estrutura de Colunas e Restrições

         Tabela         Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBIONEXOPRODUT CODIGO_PRODUTO VARCHAR2(100)            Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCBIONEXOPRODUT         CODCLI   NUMBER(6,0)            Código do cliente    CHAVE PRIMÁRIA (PK)                        —
PCBIONEXOPRODUT        CODPROD   NUMBER(6,0) Código do produto no WinThor            OPERACIONAL                        —
PCBIONEXOPRODUT         PVENDA  NUMBER(18,6)               Preço de venda            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*