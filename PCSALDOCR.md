# 📊 Tabela: PCSALDOCR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBANCO | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODCOB | VARCHAR2(4) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| VLSALDOINICIAL | NUMBER(16,2) | Valor do saldo inicial, originalmente baseado na conciliação (futuramente descontinuará). | OPERACIONAL | — |
| VLSALDOCONCILID | NUMBER(16,2) | Valor do saldo atual baseado em conciliação. | OPERACIONAL | — |
| DTULTCONCILIA | DATE | Data da ultima conciliação dos saldos. | OPERACIONAL | — |
| VLSALDOFINAL | NUMBER(18,6) | Valor do saldo final, originalmente baseado na na conciliação (futuramente descontinuará). | OPERACIONAL | — |
| CODFUNC | NUMBER(6,0) | Indica o código do funcionário responsável pelo fechamento do caixa. | OPERACIONAL | — |
| DTABERTURA | DATE | Indica a data e hora de abertura do caixa. | OPERACIONAL | — |
| DTULTCOMPENSACAO | DATE | Data da ultima compensação dos saldos. | OPERACIONAL | — |
| VLSALDOCOMPENSADO | NUMBER(16,2) | Valor do saldo compensado. | OPERACIONAL | — |
| DTREFERENCIA | DATE | Data de referência do resgistro. | OPERACIONAL | — |
| DTGERACAO | DATE | Data em que o registro foi gerado. | OPERACIONAL | — |
| VLSALDOINICIALCONCIL | NUMBER(16,2) | Novo valor do saldo inicial baseado na conciliação. | OPERACIONAL | — |
| VLSALDOINICIALCOMP | NUMBER(16,2) | Novo valor do saldo inicial baseado na compensação. | OPERACIONAL | — |
| VLSALDOFINALCONCIL | NUMBER(16,2) | Novo valor do saldo final baseado na conciliação. | OPERACIONAL | — |
| VLSALDOFINALCOMP | NUMBER(16,2) | Novo valor do saldo final baseado na compensação. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
