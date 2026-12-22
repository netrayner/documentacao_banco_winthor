# 📊 Tabela: PCBENSMANUTENCAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMANUTENCAO | NUMBER(6,0) | Indica o código da manutenção. | CHAVE PRIMÁRIA (PK) | — |
| DESCMANUTENCAO | VARCHAR2(100) | Indica a descricao manutenção. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Indica o número da transação. | OPERACIONAL | — |
| TIPOTRANSACAO | VARCHAR2(2) | Indica o tipo da transação. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do bem. | OPERACIONAL | — |
| LOCALMANUTENCAO | VARCHAR2(80) | Indica o local da manutenção. | OPERACIONAL | — |
| RESPMANUTENCAO | VARCHAR2(40) | Indica o responsavel pela manutenção. | OPERACIONAL | — |
| SUSPBEMMANUTENCAO | VARCHAR2(1) | Indica se suspende bem durante a manutenção. | OPERACIONAL | — |
| DATASAIDA | DATE | Indica a data da saida para manutenção. | OPERACIONAL | — |
| DATAPREVRETORNO | DATE | Indica a data da previsao de retorno da manutenção. | OPERACIONAL | — |
| DATARETORNO | DATE | Indica a data do retorno da manutenção. | OPERACIONAL | — |
| NUMORDEMSERVICO | VARCHAR2(20) | Indica o número da ordem de serviço. | OPERACIONAL | — |
| SEQBENSPATRIMONIAIS | NUMBER(10,0) | Sequência do bem individualizado. | OPERACIONAL | — |
| CODSUSPENSAO | NUMBER(6,0) | Indica o código da suspensão. | OPERACIONAL | — |
| ROTINAINSERT | VARCHAR2(100) | Registra o código de rotina e versão que inseriu o registro. | OPERACIONAL | — |
| ROTINAUPDATE | VARCHAR2(100) | Registra o código de rotina e versão que fez a ultima alteração no registro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
