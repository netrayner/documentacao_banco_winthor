# 📊 Tabela: PCPRODCOTACAOIMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPRODCOTACAOIMP | NUMBER(8,0) | Chave primária | CHAVE PRIMÁRIA (PK) | — |
| NUMCOTACAO | NUMBER(8,0) | Número da cotação | CHAVE ESTRANGEIRA (FK) | [PCCOTACAOIMP](PCCOTACAOIMP.md) |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Descrição do produto | OPERACIONAL | — |
| QTPEDIDA | NUMBER(14,4) | Quantidade pedida | OPERACIONAL | — |
| QTSUGESTAO | NUMBER(14,4) | Quantidade sugerida | OPERACIONAL | — |
| PEDIDOGERADO | CHAR(1) | Flag verificando se o pedido foi emitido | OPERACIONAL | — |
| UNIDADE | CHAR(2) | Unidade do produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
