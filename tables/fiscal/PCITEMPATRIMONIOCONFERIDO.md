# 📊 Tabela: PCITEMPATRIMONIOCONFERIDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Filial do equipamento. | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Número do pedidos do produto que controla equip. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto. | CHAVE PRIMÁRIA (PK) | — |
| CODEQUIPAMENTO | NUMBER(10,0) | Código identificados do equipamento. | OPERACIONAL | — |
| IDPATRIMONIO | VARCHAR2(75) | ID do patrimônio do equipamento conferido.. | CHAVE PRIMÁRIA (PK) | — |
| NUMCAR | NUMBER(8,0) | Número de carregamento do pedido em conferência. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota do pedido | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação de saída. | OPERACIONAL | — |
| QTCONF | NUMBER(20,4) | Quantidade conferida. | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Código do conferente. | OPERACIONAL | — |
| DATACONF | DATE | Data da conferência. | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código auxiliar do produto. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
