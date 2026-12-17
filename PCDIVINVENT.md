# 📊 Tabela: PCDIVINVENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMINVENT | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QT | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| DTVAL | DATE | Sem descrição | OPERACIONAL | — |
| DTATUALIZACAO | DATE | Sem descrição | OPERACIONAL | — |
| CODENDERECO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| QTDIV | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| QTESTENDERECADA | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| QTESTGER | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| DTPENULTIMOINV | DATE | Sem descrição | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTRESERV | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| LEGENDA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QTENDAVARIA | NUMBER(20,8) | Quantidade de avaria. | OPERACIONAL | — |
| QTENDEXCESSO | NUMBER(20,8) | Quantidade de excesso. | OPERACIONAL | — |
| QTENDCROSS | NUMBER(20,8) | Quantidade de crossdocking. | OPERACIONAL | — |
| QTENDFALTA | NUMBER(20,8) | Quantidade de falta. | OPERACIONAL | — |
| QTAVARIA | NUMBER(20,6) | Quantidade de avaria para cada produto na atualização do inventario. | OPERACIONAL | — |
| QTENDSTAGE | NUMBER(20,8) | Quantida do produto que estava em endereço de stage no momento da atualização gerencial. | OPERACIONAL | — |
| VERSAOATUALIZACAO | NVARCHAR2(28) | VERSÃO DA ATUALIZAÇÃO | OPERACIONAL | — |
| ROTINAATUALIZACAO | NUMBER(6,0) | ROTINA DA ATUALIZAÇÃO | OPERACIONAL | — |
| FILIALGESTAOWMS | VARCHAR2(2) | Filial de Gestão do WMS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
