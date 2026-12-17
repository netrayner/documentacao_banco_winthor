# 📊 Tabela: PCMETAOSCOMOD

> **Descrição (Oracle):** Tabela das metas de comodato e ordem de serviço

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMMETA | NUMBER(8,0) | Campo para armazenar o código da meta | OPERACIONAL | — |
| CODSERVICO | NUMBER(6,0) | Código do serviço\tCampo para armazenar o código do serviço | OPERACIONAL | — |
| QTDSERVICO | NUMBER(10,0) | Quantidade serviço\tCampo para armazenar a quantidade serviço | OPERACIONAL | — |
| CODPRODUT | NUMBER(6,0) | Código do produto\tCampo para armazenar o código do produto | OPERACIONAL | — |
| QTDPRODUT | NUMBER(10,0) | Quantidade produto\tCampo para armazenar a quantidade produto | OPERACIONAL | — |
| CODCLIENT | NUMBER(6,0) | Código cliente\tCampo para armazenar o código do cliente | OPERACIONAL | — |
| QTDCLIENT | NUMBER(10,0) | Quantidade cliente\tCampo para armazenar a quantidade de cliente | OPERACIONAL | — |
| PORQTDCLIENTVISITADOS | VARCHAR2(1) | Apurar meta por quantidade de clientes visitados\tCampo para armazenar se a meta será apurada por quantidade de clientes visitados (indicador utilizado apenas para a meta por ranking). | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
