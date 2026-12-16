# 📊 Tabela: PCLOGPREST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data de exclusão | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Núm. Transação de venda | OPERACIONAL | — |
| DUPLIC | NUMBER(10,0) | Número da duplicata | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Prestação | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da cobrança | OPERACIONAL | — |
| DTVENC | DATE | Data vencimento título | OPERACIONAL | — |
| VALOR | NUMBER(14,2) | Valor do título | OPERACIONAL | — |
| DTPAG | DATE | Data de pagamento do título | OPERACIONAL | — |
| VPAGO | NUMBER(14,2) | Valor pago | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(80) | Rotina que fez exclusão | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Usuário da exclusão | OPERACIONAL | — |
| MAQUINA | VARCHAR2(80) | Máquina da exclusão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
