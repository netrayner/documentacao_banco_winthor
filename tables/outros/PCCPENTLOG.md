# 📊 Tabela: PCCPENTLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| RECNUM | NUMBER(8,0) | Sequêncial do Registro | CHAVE PRIMÁRIA (PK) | — |
| DTLANC | DATE | Data de Lançamento | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor | OPERACIONAL | — |
| DUPLIC | VARCHAR2(1) | Numero da Duplicata | OPERACIONAL | — |
| DTVENC | DATE | Data de Vencimento | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da Nota | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da Conta | OPERACIONAL | — |
| CODFORNEC | NUMBER(8,0) | Código do Fornecedor | OPERACIONAL | — |
| HISTORICO | VARCHAR2(200) | Histórico 1 | OPERACIONAL | — |
| HISTORICO2 | VARCHAR2(200) | Histórico 2 | OPERACIONAL | — |
| LOCALIZACAO | VARCHAR2(20) | Histórico 3 | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da Transação de Entrada | OPERACIONAL | — |
| CODROTINACAD | VARCHAR2(40) | Código da rotina de Cadastro | OPERACIONAL | — |
| VLCOTACAO | NUMBER(18,6) | Valor cotação fiscal | OPERACIONAL | — |
| VLCOTACAOCUSTO | NUMBER(18,6) | Valor cotação gerencial | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido de Compra | OPERACIONAL | — |
| VLDESCFIN | NUMBER(14,2) | VALOR DO DESCONTO FINANCEIRO | OPERACIONAL | — |
| NUMNOTASERVICO | VARCHAR2(60) | Campo de 60 caracteres para numero de nota de serviço. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
