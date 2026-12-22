# 📊 Tabela: PCPREREQMATCONSUMOC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPREREQUISICAO | NUMBER(8,0) | Numero da requisicao | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Filial da pré-requisição | OPERACIONAL | — |
| DATA | DATE | Data da pré-requisição | OPERACIONAL | — |
| CODFUNCREQ | NUMBER(8,0) | Funcionário requisitante | OPERACIONAL | — |
| MOTIVO | VARCHAR2(60) | Motivo da pré-requisição | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação da pré-requisição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda. | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW(16) | Identifica a integração com My Frota. | OPERACIONAL | — |
| PRERECORIGEM | VARCHAR2(10) | Prerequisito original. | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(10) | Indica o código da requisição de material na SofitView | OPERACIONAL | — |
| STATUSAPROVACAO | VARCHAR2(2) | Status da Pré-Requisição | OPERACIONAL | — |
| RESPONSAVELSTATUS | NUMBER(8,0) | Responável pela Aprovação | OPERACIONAL | — |
| DATASTATUS | DATE | Data/ hora (SYSDATE) na gravação do servidor | OPERACIONAL | — |
| DTULTALTERSOFITVIEW | DATE | Data de alteração | OPERACIONAL | — |
| DTEXCLUSAOSOFITVIEW | DATE | Data de exclusão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
