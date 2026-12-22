# 📊 Tabela: PCVISITA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODVISITA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODMOTIVO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODOPERADORA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| ASSUNTO | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| CONTATO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| HRINICIAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| HRFINAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DIASEMANA | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| VISITADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| MINUTOINICIAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOFINAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Informar módulo que originou a visita. | OPERACIONAL | — |
| SEQVISITA | NUMBER(6,0) | Sequência para visitação de clientes. | OPERACIONAL | — |
| CODMOTAGENDA | NUMBER(8,0) | Armazena o Motivo de Agendamento informado na Rotina 1912 quando o atendimento, proveniente de uma agenda | OPERACIONAL | — |
| CANCELADO | VARCHAR2(1) | Informa está cancelado | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(100) | Observação de cancelamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
