# 📊 Tabela: PCPEDIFVCULTURA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(10,0) | Número Pedido RCA | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Código do Usuário | CHAVE PRIMÁRIA (PK) | — |
| DTABERTURAPEDPALM | DATE | Data Abertura Pedido | CHAVE PRIMÁRIA (PK) | — |
| DTFECHAMENTOPEDPALM | DATE | Data Fechamento do Pedido | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Número da Sequencia | CHAVE PRIMÁRIA (PK) | — |
| QUANTIDADE | NUMBER(20,6) | Quantidade | OPERACIONAL | — |
| CODCULTURA | NUMBER(4,0) | Código da Cultura Agrícola | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | NUMBER(20,0) | Código Auxiliar | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
