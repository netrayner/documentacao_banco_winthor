# 📊 Tabela: PCPLANOCONTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPLANOCONTA | NUMBER(5,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NOME_PLANOCONTA | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| MASCARA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| NIVEL_ATIVO | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| NIVEL_PASSIVO | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| NIVEL_RECEITA | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| NIVEL_DESPESA | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| NIVEL_CUSTO | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| CONTALUCRO | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| CONTAPREJUIZO | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| CONTARESULTADO | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| TODACONTARECEBELANCTO | CHAR(1) | Sem descrição | OPERACIONAL | — |
| CODCONTASINTETICAFORNEC | VARCHAR2(20) | Indica grupo de fornecedores no plano de contas do contábil, para fins de integração e utilização da rotina 2124. | OPERACIONAL | — |
| UTILIZA_PLANOCONTASPED | VARCHAR2(1) | Indica se utiliza o plano de contas referencial. | OPERACIONAL | — |
| CODCONTASINTETICACLIENTE | VARCHAR2(20) | Indica a conta sintética cliente. | OPERACIONAL | — |
| CODCONTASINTETICARCA | VARCHAR2(20) | Código da Conta Contábil Sintética do RCA | OPERACIONAL | — |
| TIPOPLANOCONTAREF | VARCHAR2(2) | Indica o tipo do plano de contas | OPERACIONAL | — |
| UTILIZACONTAUNICAFORNEC | VARCHAR2(1) | Determina se plano de conta utiliza uma conta para cada fornecedor ou somente uma para todos | OPERACIONAL | — |
| UTILIZACONTAUNICACLIENTE | VARCHAR2(1) | Determina se plano de conta utiliza uma conta para cada cliente ou somente uma para todos | OPERACIONAL | — |
| UTILIZACONTAUNICARCA | VARCHAR2(1) | Determina se plano de conta utiliza uma conta para cada RCA ou somente uma para todos | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
