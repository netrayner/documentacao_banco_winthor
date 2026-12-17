# 📊 Tabela: PCRECEBIMENTOJUROSDESCONTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Número da Transação de Venda | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da Prestação | OPERACIONAL | — |
| CODCLI | NUMBER(9,0) | Código do Cliente | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| VPAGO | NUMBER(10,2) | Valor Pago | OPERACIONAL | — |
| VALORMULTA | NUMBER(10,2) | Valor da Multa | OPERACIONAL | — |
| VALORJUROS | NUMBER(10,2) | Valor do Juro | OPERACIONAL | — |
| VALORDESC | NUMBER(10,2) | Valor do Desconto | OPERACIONAL | — |
| DTPAG | DATE | Data do Pagamento | OPERACIONAL | — |
| NUMTRANSVENDAORIG | NUMBER(10,0) | Número da Transação Original | OPERACIONAL | — |
| PRESTORIG | VARCHAR2(2) | Prestação de Origem | OPERACIONAL | — |
| GERADONF | VARCHAR2(1) | Gerado Nota Fiscal | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
