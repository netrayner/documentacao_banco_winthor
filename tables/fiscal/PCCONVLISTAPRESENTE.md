# 📊 Tabela: PCCONVLISTAPRESENTE

> **Descrição (Oracle):** Tabela de convidados que compraram itens da lista presente

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMLISTA | NUMBER(6,0) | Número de Identificação da Lista | OPERACIONAL | — |
| DATACOMPRA | DATE | Data da Compra | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do Cliente | OPERACIONAL | — |
| NOMECONVIDADO | VARCHAR2(100) | Nome Convidado | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Código de barras do produto | OPERACIONAL | — |
| QTDE | NUMBER(10,2) | Quantidade | OPERACIONAL | — |
| CODIGO | NUMBER(10,0) | Codigo sequencial dos convidados | CHAVE PRIMÁRIA (PK) | — |
| BAIXAMANUAL | VARCHAR2(1) | Indicador de baixa manual do item | OPERACIONAL | — |
| CODFUNCBAIXAMANUAL | NUMBER(6,0) | Codigo do funcionário que baixou item | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(4000) | Mensagem Convidado | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação da venda, realizada pelo PDV. | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | Número do orçamento para identificar de onde esse cliente baixou a venda | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
