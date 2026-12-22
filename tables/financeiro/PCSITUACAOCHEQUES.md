# 📊 Tabela: PCSITUACAOCHEQUES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBANCO | NUMBER(4,0) | Número do banco | CHAVE PRIMÁRIA (PK) | — |
| NUMAGENCIA | NUMBER(4,0) | Número da agência | CHAVE PRIMÁRIA (PK) | — |
| NUMCHEQUE | NUMBER(8,0) | Número do cheque | CHAVE PRIMÁRIA (PK) | — |
| NUMCONTA | NUMBER(10,0) | Número da conta | CHAVE PRIMÁRIA (PK) | — |
| DVCHEQUE | NUMBER(1,0) | DV do Cheque | OPERACIONAL | — |
| VALOR | NUMBER(10,2) | Valor do cheque | OPERACIONAL | — |
| CPFCNPJ | VARCHAR2(18) | CPF / CNPJ do cheque | CHAVE PRIMÁRIA (PK) | — |
| UF | VARCHAR2(2) | UF do cheque | OPERACIONAL | — |
| SITUACAO | VARCHAR2(2) | Situação do cheque | OPERACIONAL | — |
| FUNCLIBERACAO | NUMBER(8,0) | Funcionário que liberou o cheque | OPERACIONAL | — |
| NUMPEDIDO | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| ID_PCSERASA_CONSULTAS | NUMBER(10,0) | ID da tabela PCSERASA_CONSULTAS | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento | OPERACIONAL | — |
| CHEQUEUTILIZADO | VARCHAR2(1) | Cheque utilizado | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(1000) | Observação do cheque. | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | NÚMERO DO ORÇAMENTO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
