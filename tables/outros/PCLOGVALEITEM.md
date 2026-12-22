# 📊 Tabela: PCLOGVALEITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do Pedido da devolução. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| QTDEVOLVIDA | NUMBER(20,6) | Quantidade devolvida do item no pedido. | OPERACIONAL | — |
| OBS | VARCHAR2(75) | Observação da devolução. | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Preço de Venda do item. | OPERACIONAL | — |
| DATA | DATE | Data da devolução. | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Usuário que realizou a devolução. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do pedido. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
