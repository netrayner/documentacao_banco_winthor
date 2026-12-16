# 📊 Tabela: PCCONFORDENACAOOSWMS_ITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODORDENACAOITENS | NUMBER(4,0) | Código da ordenação dos ítens | CHAVE PRIMÁRIA (PK) | — |
| CODORDENACAO | NUMBER(4,0) | Código da ordenação | CHAVE ESTRANGEIRA (FK) | [PCCONFORDENACAOOSWMS](PCCONFORDENACAOOSWMS.md) |
| TIPO_ORDENACAO | VARCHAR2(2) | Tipo da ordenação - o.s./ítens | OPERACIONAL | — |
| ORDEM | NUMBER(5,0) | Sequencia dos valores | OPERACIONAL | — |
| VALOR | NUMBER(5,0) | Valor do ítem | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
