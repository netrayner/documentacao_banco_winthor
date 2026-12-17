# 📊 Tabela: PCBENEFICDESTINO

> **Descrição (Oracle):** Criar tabela para armazenar itens do pedido de beneficiamento, referente aos produtos de retorno.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPRODORIGEM | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| PUNIT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTENTREGUE | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| QTPERDA | NUMBER(14,8) | Quantidade de perda do produto  beneficiado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
