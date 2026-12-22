# 📊 Tabela: PCOCORCHPROPRIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOCORRENCIA | NUMBER(10,0) | Número da Ocorrência | CHAVE PRIMÁRIA (PK) | — |
| CODOCORRENCIA | NUMBER(2,0) | Código da Ocorrência | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(200) | Descrição da Ocorrência | OPERACIONAL | — |
| DATA | DATE | Data da Ocorrência | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do Caixa | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Código do Operador de Caixa | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da Transação de Venda | OPERACIONAL | — |
| CODFUNCAUTORIZ | NUMBER(8,0) | Código do Fiscal Autorizador | OPERACIONAL | — |
| DTAUTORIZ | DATE | Data da Autorização | OPERACIONAL | — |
| NUMCHEQUE | NUMBER(10,0) | Número do Cheque | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
