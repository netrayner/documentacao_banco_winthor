# 📊 Tabela: PCAPLICVERBAPEDI

> **Descrição (Oracle):** GRAVAR DEMONSTRAÇÃO DE PROCESSO DE APLICAÇÃO DE VERBAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMVERBA | NUMBER(6,0) | Número da verba utilizado na aplicação. | OPERACIONAL | — |
| DATA | DATE | Data e hora da aplicação. | OPERACIONAL | — |
| NUMAPLIC | NUMBER(18,6) | Número da aplicação. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto utilizado na aplicação. | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQPED | NUMBER(6,0) | Número de seqüência do item no pedido(caso seja o mesmo item no pedido). | CHAVE PRIMÁRIA (PK) | — |
| VLVERBACMV | NUMBER(18,6) | Valor utilizado na  aplicação rebaixa CMV. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido de venda utilizado na aplicação. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial utilizado na aplicação. | OPERACIONAL | — |
| ROTINALANC | NUMBER(6,0) | Código da rotina utilizado na aplicação. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do usuário que executou a aplicação. | OPERACIONAL | — |
| VLCUSTOFINANT | NUMBER(18,6) | Valor do custo financeiro anterior (CMV) | OPERACIONAL | — |
| VLCUSTOREALANT | NUMBER(18,6) | Valor do custo real anterior (CMV) | OPERACIONAL | — |
| CODPRODPRINC | NUMBER(9,0) | Código do produto principal | OPERACIONAL | — |
| ROTINALANCVERSAO | VARCHAR2(32) | Gravar a rotina e versão | OPERACIONAL | — |
| QTITEM | NUMBER(20,6) | Quantidade do item rebaixado | OPERACIONAL | — |
| QTTOTALREBAIXA | NUMBER(20,6) | Quantidade total da familia do item rebaixado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
