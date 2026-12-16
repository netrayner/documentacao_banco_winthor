# 📊 Tabela: PCDOCARRECADACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMODELO | NUMBER(2,0) | Código do modelo. | OPERACIONAL | — |
| UF | VARCHAR2(2) | Uf beneficiada. | OPERACIONAL | — |
| NUMDOC | VARCHAR2(20) | Número do documento. | OPERACIONAL | — |
| AUTENTBANCARIA | VARCHAR2(100) | Autentificação bancária. | OPERACIONAL | — |
| VLTOTARRECADACAO | NUMBER(16,2) | Valor total da arrecadação. | OPERACIONAL | — |
| DTVENCIMENTO | DATE | Data do vencimento. | OPERACIONAL | — |
| DTPAGAMENTO | DATE | Data do pagamento. | OPERACIONAL | — |
| CODDOC | NUMBER(6,0) | Código do documento. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de entrada. | OPERACIONAL | — |
| CODCONT | NUMBER(10,0) | Código da conta. | OPERACIONAL | — |
| TIPOIMPGNRE | NUMBER(2,0) | Tipo Imposto GNRE | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
