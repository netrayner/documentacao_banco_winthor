# 📊 Tabela: PCLOTECLI

### Estrutura de Colunas e Restrições

   Tabela  Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOTECLI  CODCLI  NUMBER(6,0)  Código do cliente.    CHAVE PRIMÁRIA (PK)                        —
PCLOTECLI CODPROD  NUMBER(6,0)  Código do produto.    CHAVE PRIMÁRIA (PK)                        —
PCLOTECLI NUMLOTE VARCHAR2(15)     Número do lote.    CHAVE PRIMÁRIA (PK)                        —
PCLOTECLI  QTLOTE NUMBER(21,8) Quantidade no lote.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*