# 📊 Tabela: PCHISTORICOSMOTOROFERTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDECF | NUMBER(10,0) | Código do pedido | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data histórico | OPERACIONAL | — |
| DADOSMOTOROFERTA | CLOB | Dados do motor de oferta | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Define se foi exportado ou não | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DADOSENVIO | CLOB | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
