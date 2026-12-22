# 📊 Tabela: PCNFENTPISCOFINS

> **Descrição (Oracle):** Tabela de tributação PISCOFINS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTRIBPISCOFINS | NUMBER(3,0) | Código situação tributária PIS/COFINS | CHAVE PRIMÁRIA (PK) | — |
| VLBASEPIS | NUMBER(18,6) | Valor da base PIS | OPERACIONAL | — |
| VLBASECOFINS | NUMBER(18,6) | Valor da base COFINS | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Valor do percentual do PIS | CHAVE PRIMÁRIA (PK) | — |
| PERCOFINS | NUMBER(12,4) | Valor do percentual do COFINS | CHAVE PRIMÁRIA (PK) | — |
| VLCOFINS | NUMBER(18,6) | Valor do Cofins | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do Pis | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número transação de entrada | OPERACIONAL | — |
| NATCREDITO | VARCHAR2(2) | Natureza de Crédito de PIS/COFINS das notas fiscais de serviços adquiridos. | OPERACIONAL | — |
| NUMTRANSPISCOFINS | NUMBER(10,0) | Número de transação de PIS/COFINS. | CHAVE PRIMÁRIA (PK) | — |
| CODCONT | NUMBER(10,0) | Conta contábil | OPERACIONAL | — |
| CODCONTACONTSPED | VARCHAR2(255) | Código da conta contábil que será utilizada no sped | OPERACIONAL | — |
| PERCREDBASEPISCOFINSFRETE | NUMBER(12,4) | Percentual de redução da base para o calculo pis/cofins Frete | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
