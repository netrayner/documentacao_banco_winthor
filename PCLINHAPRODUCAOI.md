# 📊 Tabela: PCLINHAPRODUCAOI

### Estrutura de Colunas e Restrições

          Tabela       Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLINHAPRODUCAOI     CODLINHA  NUMBER(8,0) Código da Linha de Produção.    CHAVE PRIMÁRIA (PK)                        —
PCLINHAPRODUCAOI      CODPROD  NUMBER(6,0)           Código do produto.    CHAVE PRIMÁRIA (PK)                        —
PCLINHAPRODUCAOI  CODFUNCLANC  NUMBER(8,0) Usuário resp. pelo cadastro.            OPERACIONAL                        —
PCLINHAPRODUCAOI       DTLANC         DATE            Data de cadastro.            OPERACIONAL                        —
PCLINHAPRODUCAOI    CODFILIAL  VARCHAR2(2)            Código de Filial.    CHAVE PRIMÁRIA (PK)                        —
PCLINHAPRODUCAOI CODFUNCLIDER  NUMBER(8,0) Código do funcionário lider.    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*