# 📊 Tabela: PCEQUIFAX

### Estrutura de Colunas e Restrições

   Tabela          Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEQUIFAX              ID  NUMBER(5,0)               Identificador do Registro    CHAVE PRIMÁRIA (PK)                        —
PCEQUIFAX   IDTIPOPRODUTO  NUMBER(2,0)            Código do produto da Equifax            OPERACIONAL                        —
PCEQUIFAX NOMETIPOPRODUTO VARCHAR2(30)         Descrição do Produto da Equifax            OPERACIONAL                        —
PCEQUIFAX        DATAHORA         DATE          Data/Hora Execução da Consulta            OPERACIONAL                        —
PCEQUIFAX         CODFUNC VARCHAR2(10)     Funcionário que executou a pesquisa            OPERACIONAL                        —
PCEQUIFAX          CODCLI  NUMBER(6,0) Código do Cliente Utilizado na Consulta            OPERACIONAL                        —
PCEQUIFAX            CNPJ VARCHAR2(20)                     CPF/CNPJ do cliente            OPERACIONAL                        —
PCEQUIFAX             XML         CLOB              XML de retorno da consulta            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*