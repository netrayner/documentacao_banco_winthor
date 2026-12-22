# 📊 Tabela: PCALIENACLIENTE

> **Descrição (Oracle):** Grava dados de alienação com cliente

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código do cliente | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da fililal | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do vendedor | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da cobrança | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | OPERACIONAL | — |
| PRAZO1 | NUMBER(4,0) | Prazo da parcela 01 | OPERACIONAL | — |
| PRAZO2 | NUMBER(4,0) | Prazo da parcela 02 | OPERACIONAL | — |
| PRAZO3 | NUMBER(4,0) | Prazo da parcela 03 | OPERACIONAL | — |
| PRAZO4 | NUMBER(4,0) | Prazo da parcela 04 | OPERACIONAL | — |
| PRAZO5 | NUMBER(4,0) | Prazo da parcela 05 | OPERACIONAL | — |
| PRAZO6 | NUMBER(4,0) | Prazo da parcela 06 | OPERACIONAL | — |
| PRAZO7 | NUMBER(4,0) | Prazo da parcela 07 | OPERACIONAL | — |
| PRAZO8 | NUMBER(4,0) | Prazo da parcela 08 | OPERACIONAL | — |
| PRAZO9 | NUMBER(4,0) | Prazo da parcela 09 | OPERACIONAL | — |
| PRAZO10 | NUMBER(4,0) | Prazo da parcela 10 | OPERACIONAL | — |
| PRAZO11 | NUMBER(4,0) | Prazo da parcela 11 | OPERACIONAL | — |
| PRAZO12 | NUMBER(4,0) | Prazo da parcela 12 | OPERACIONAL | — |
| DTENTREGA | NUMBER(8,0) | Período para Entrega (em dias) | OPERACIONAL | — |
| DTFATURA | NUMBER(8,0) | Período para Faturamento (em dias) | OPERACIONAL | — |
| CODTRANSP | NUMBER(6,0) | Código da Transportadora | OPERACIONAL | — |
| PRECO | VARCHAR2(2) | Preço de Venda (A / T) | OPERACIONAL | — |
| IMPMENORUNIDADE | VARCHAR2(1) | Importar pedido na menor unidade de venda (S / N) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
