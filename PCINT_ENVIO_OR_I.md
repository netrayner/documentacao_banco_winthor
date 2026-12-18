# 📊 Tabela: PCINT_ENVIO_OR_I

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ORDEMRECEBIMENTO | NUMBER(7,0) | NUMERO DA OR | OPERACIONAL | — |
| CODIGOPRODUTO | VARCHAR2(20) | Codigo Produto | OPERACIONAL | — |
| QTDE | VARCHAR2(6) | Quantidade | OPERACIONAL | — |
| NUMEROLOTE | VARCHAR2(20) | Identificador do lote do produto | OPERACIONAL | — |
| ESTADO | VARCHAR2(15) | Estado do Produto. NORMAL, DANIFICADO e T — TRUNCADO | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Determina se o status da linha de registro, podendo o status definir se houve integração, se houve erro na tentativa de integração ou se está aguardando integração. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação a ser gravada quando a integração resultar em erro. | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade do lote | OPERACIONAL | — |
| DTFABRICACAO | DATE | Data de fabricação do lote | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
