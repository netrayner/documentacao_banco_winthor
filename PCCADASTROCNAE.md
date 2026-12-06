# 📊 Tabela: PCCADASTROCNAE

### Estrutura de Colunas e Restrições

        Tabela     Coluna   Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCADASTROCNAE     CODIGO   NUMBER(10,0)   Código sequencial    CHAVE PRIMÁRIA (PK)                        —
PCCADASTROCNAE  DESCRICAO VARCHAR2(1000)   Descrição do CNAE            OPERACIONAL                        —
PCCADASTROCNAE       CNAE VARCHAR2(1000)         Código CNAE            OPERACIONAL                        —
PCCADASTROCNAE        NCM   VARCHAR2(60)          Código NCM            OPERACIONAL                        —
PCCADASTROCNAE   ALIQUOTA   NUMBER(18,2) Alíquota Referencia            OPERACIONAL                        —
PCCADASTROCNAE     MESANO    VARCHAR2(7)  Mês/Ano Referencia            OPERACIONAL                        —
PCCADASTROCNAE CODIGOCNAE    VARCHAR2(8)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*