# 📊 Tabela: PCLOGFATECF

> **Descrição (Oracle):** Tabela de Cabeçalho de Log de Faturamento

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(8,0) | Chave primária. | OPERACIONAL | — |
| DATA | DATE | Data do log. | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Número do pedido. | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | Número do orçamento. | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa. | OPERACIONAL | — |
| NUMVALE | NUMBER(10,0) | Número do vale. | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Serial do equipamento. | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Código do vendedor. | OPERACIONAL | — |
| VERSAO | VARCHAR2(40) | Versão do faturamento. | OPERACIONAL | — |
| CODROTINA | NUMBER(5,0) | Código da rotina que vendeu. | OPERACIONAL | — |
| TABELA | VARCHAR2(30) | Tabela em inclusão. | OPERACIONAL | — |
| FINALIZADOCOMSUCESSO | VARCHAR2(1) | Status do item importado pelo faturamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
