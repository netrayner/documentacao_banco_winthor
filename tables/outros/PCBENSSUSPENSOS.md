# 📊 Tabela: PCBENSSUSPENSOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSUSPENSAO | NUMBER(6,0) | Indica o código da suspensão. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Indica o codigo da filial. | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Indica o numero da transação. | OPERACIONAL | — |
| TIPOTRANSACAO | VARCHAR2(2) | Indica o tipo da transação. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o codigo do bem. | OPERACIONAL | — |
| TIPOSUSPENSAO | VARCHAR2(2) | Indica qual o tipo da suspensão do bem. | OPERACIONAL | — |
| DATAINICIAL | DATE | Indica a data inicial. | OPERACIONAL | — |
| DATAFINAL | DATE | Indica a data final. | OPERACIONAL | — |
| GERADOPORMANUTENCAO | VARCHAR2(1) | Suspensão gerada por manutenção de bens. | OPERACIONAL | — |
| SEQBENSPATRIMONIAIS | NUMBER(10,0) | Sequência do bem individualizado. | OPERACIONAL | — |
| ROTINAINSERT | VARCHAR2(100) | Registra o código de rotina e versão que inseriu o registro. | OPERACIONAL | — |
| ROTINAUPDATE | VARCHAR2(100) | Registra o código de rotina e versão que fez a ultima alteração no registro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
