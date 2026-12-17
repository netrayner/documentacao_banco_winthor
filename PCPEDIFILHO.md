# 📊 Tabela: PCPEDIFILHO

> **Descrição (Oracle):** Tabela de log da emissão do mapa das notas de simples remessa

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Número de sequencia | CHAVE PRIMÁRIA (PK) | — |
| CODPRODFILHO | NUMBER(6,0) | Código do produto filho | CHAVE PRIMÁRIA (PK) | — |
| QTDE | NUMBER(20,6) | Qtde. do produto | OPERACIONAL | — |
| QTSEPARADA | NUMBER(20,6) | Qtde. separada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
