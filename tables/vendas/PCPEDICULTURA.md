# 📊 Tabela: PCPEDICULTURA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido no winthor | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Número da Sequência | CHAVE PRIMÁRIA (PK) | — |
| QUANTIDADE | NUMBER(20,6) | Quantidade | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código Auxiliar | OPERACIONAL | — |
| CODCULTURA | NUMBER(4,0) | Código da Cultura | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
