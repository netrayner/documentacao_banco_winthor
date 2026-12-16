# 📊 Tabela: PCITEMPECACONFERIDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código filial do pedido | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Número do pedido vinculo a venda | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | codigo do produto | CHAVE PRIMÁRIA (PK) | — |
| QTCONF | NUMBER(20,6) | Quantidade conferida | OPERACIONAL | — |
| ID_PECA | NUMBER(20,0) | Identificador único da peça | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Sequencia do item. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
