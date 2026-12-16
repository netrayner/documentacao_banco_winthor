# 📊 Tabela: PCPEDCOMPRAOPERLOGITE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(15,0) | Número do Pedido | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Código do Fornecedor | CHAVE PRIMÁRIA (PK) | — |
| QTPED | NUMBER(20,6) | Qtde. Pedida | OPERACIONAL | — |
| QTATEND | NUMBER(20,6) | Qtde. Atendida | OPERACIONAL | — |
| INTEGRADORAPROD | NUMBER(6,0) | Código da Integradora do Produto | OPERACIONAL | — |
| PRECO | NUMBER(18,6) | Preço do Produto | OPERACIONAL | — |
| PERCDESC | NUMBER(12,4) | Percentual de desconto do produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
