# 📊 Tabela: PCUSURFILRETIRA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | identificador do registro | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Código do RCA | OPERACIONAL | — |
| CODFUNC | NUMBER(6,0) | Código do usuário no menu do winthor | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(2) | Origem do pedido | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Código da filial retira | OPERACIONAL | — |
| CODFILIALVENDA | VARCHAR2(2) | Código da filial de venda | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
