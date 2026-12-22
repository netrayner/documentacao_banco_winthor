# 📊 Tabela: PCFILASUPPLI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Indica qual o número da chave da informação (numtransvenda, numtransent) | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de transação de entrada | OPERACIONAL | — |
| TIPOINF | VARCHAR2(25) | Indica qual o tipo da informação: Possiveis tipos: 01 - Compra 02 - Prorrogação de Vencimento 03 — Cancelamento Total de Compra 04 — Retorno de Cadastro de Cliente e Alteração de Limite 06 — Alteração de Dados Cadastrais 10 — Cancelamento Parcial de Compra 11 — Bonificação 24-Pagamento de boleto de transação rejeitada | OPERACIONAL | — |
| ENVIADOSUPPLI | VARCHAR2(1) | Sim ou não | OPERACIONAL | — |
| APROVADOSUPPLI | VARCHAR2(1) | Aprovado no sistema suppliercard? | OPERACIONAL | — |
| CONDFINANC | VARCHAR2(9) | Condição de financiamento | OPERACIONAL | — |
| DTVENC1 | DATE | Primeira data de vencimento | OPERACIONAL | — |
| DTVENC2 | DATE | Segunda data de vencimento | OPERACIONAL | — |
| PLANO | NUMBER(2,0) | Identificador do plano | OPERACIONAL | — |
| DTHORAINC | DATE | data em que foi inserida a informação na tabela | OPERACIONAL | — |
| CODROTINACAD | NUMBER(5,0) | Rotina que inseriu o registro | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Prestação | OPERACIONAL | — |
| NOMEARQENVIO | VARCHAR2(200) | Nome do arquivo de envio | OPERACIONAL | — |
| CODMOTIVOREJ | VARCHAR2(3) | Codigo do motivo de rejeição | OPERACIONAL | — |
| NOMEARQRETORNO | VARCHAR2(200) | Nome do arquivo de retorno | OPERACIONAL | — |
| DESCMOTIVOREJ | VARCHAR2(255) | Descrição do motivo de rejeição | OPERACIONAL | — |
| VLDESCFIN | NUMBER(18,6) | Valor do desconto financeiro. | OPERACIONAL | — |
| DTDESCFIN | DATE | Data do desconto financeiro. | OPERACIONAL | — |
| ID | NUMBER(22,0) | Chave única | CHAVE PRIMÁRIA (PK) | — |
| CODIGOARQUIVO | NUMBER(22,0) | Código do arquivo chave estrangeira com a tabela PCSUPPLIARQUIVO | CHAVE ESTRANGEIRA (FK) | [PCSUPPLIARQUIVO](PCSUPPLIARQUIVO.md) |
| NUMTRANSACAOSUPPLI | NUMBER(14,0) | Número de transação enviado para suppliercard | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
