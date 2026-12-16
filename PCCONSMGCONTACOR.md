# 📊 Tabela: PCCONSMGCONTACOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(6,0) | Chave da tabela | CHAVE PRIMÁRIA (PK) | — |
| IDORIGEM | VARCHAR2(20) | Chave da tabela de origem | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta | OPERACIONAL | — |
| DTLANC | DATE | Data de lançamento | OPERACIONAL | — |
| HISTORICO | VARCHAR2(200) | Histórico | OPERACIONAL | — |
| ANO | VARCHAR2(4) | Ano de lançamento | OPERACIONAL | — |
| MES | VARCHAR2(2) | Mês de lançamento | OPERACIONAL | — |
| TOTALDEBCRED | NUMBER(18,6) | Total de débitos e créditos | OPERACIONAL | — |
| VALORANOANTDEB | NUMBER(18,6) | Valor de débitos do ano anterior | OPERACIONAL | — |
| VALORANOANTCRED | NUMBER(18,6) | Valor de créditos do ano anterior | OPERACIONAL | — |
| VALORPCLANC | NUMBER(18,6) | Valor total de lançamentos | OPERACIONAL | — |
| VALORPCMOVCRFOR | NUMBER(18,6) | Valor total de verbas | OPERACIONAL | — |
| SALDOANOANT | NUMBER(18,6) | Saldo ano anterior | OPERACIONAL | — |
| DATAAPURACAO | DATE | Data de apuração | OPERACIONAL | — |
| CODUSUARIO | NUMBER(6,0) | Código do usuário | OPERACIONAL | — |
| USUARIO | VARCHAR2(100) | Nome do usuário | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
