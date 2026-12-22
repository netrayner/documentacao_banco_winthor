# 📊 Tabela: PCLOGITEMORCAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPO | VARCHAR2(1) | Tipo do orçamento(Dav, Pre-Venda, Ficha) | OPERACIONAL | — |
| NUMORCA | NUMBER(13,0) | Número do orçamento | OPERACIONAL | — |
| DTALTERACAO | DATE | Data da alteração | OPERACIONAL | — |
| HORAALTERACAO | VARCHAR2(8) | Hora alteração | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(14,0) | Código auxiliar | OPERACIONAL | — |
| QTDE | NUMBER(6,3) | Quantidade vendida | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Preço produto | OPERACIONAL | — |
| DESCONTO | NUMBER(12,2) | Desconto produto | OPERACIONAL | — |
| ACRESCIMO | NUMBER(12,2) | Acrescimo produto | OPERACIONAL | — |
| ALIQUOTA | VARCHAR2(6) | Aliquota do produto | OPERACIONAL | — |
| CANCELADO | VARCHAR2(1) | Indicador de Cancelamento | OPERACIONAL | — |
| TIPOALTERACAO | VARCHAR2(1) | Tipo da alteração | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(6) | Código da filial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
