# 📊 Tabela: PCITEMSERVICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOSSERVICO | NUMBER(6,0) | Identifica o serviço. | CHAVE PRIMÁRIA (PK) | [PCORDEMSERVICOI](PCORDEMSERVICOI.md) |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | CHAVE PRIMÁRIA (PK) | [PCPRODUT](../core/PCPRODUT.md) |
| QTDE | NUMBER(22,8) | Indica a quantidade. | OPERACIONAL | — |
| PVENDA | NUMBER(22,8) | Indica o preço de venda do produto. | OPERACIONAL | — |
| DEMONSTRACAO | VARCHAR2(1) | Indica se o produto e do tipo demonstração. | OPERACIONAL | — |
| EQUIPAMENTO | VARCHAR2(1) | Indica o produto do tipo equipamento. | OPERACIONAL | — |
| PTABELA | NUMBER(22,8) | Indica o preco de tabela. | OPERACIONAL | — |
| PERCDESC | NUMBER(22,8) | Indica o percentual de desconto. | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Código da Filial que irá retirar do estoque. | OPERACIONAL | — |
| CODEQUIPAMENTO | NUMBER(6,0) | Código equipamento do serviço | CHAVE PRIMÁRIA (PK) | — |
| NUMLOTE | VARCHAR2(15) | Número do lote | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de série do equipamento | CHAVE PRIMÁRIA (PK) | — |
| CODDEPOSITO | NUMBER(10,0) | Código do depósito onde o estoque esta armazenado na filial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
