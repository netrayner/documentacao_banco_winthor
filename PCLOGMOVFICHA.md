# 📊 Tabela: PCLOGMOVFICHA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODUSUR | NUMBER(8,0) | Código do atendente (ou garçom) que auxiliou o cliente da mesa. | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matrícula do usuário logado na rotina. | OPERACIONAL | — |
| NUMFICHA | NUMBER(10,0) | Número da mesa. | OPERACIONAL | — |
| DTABERTURA | DATE | Data e hora da abertura da mesa. | OPERACIONAL | — |
| DTGRAVACAO | DATE | Data e hora da gravação da mesa. | OPERACIONAL | — |
| DTCANCELAMENTO | DATE | Data e hora do cancelamento da edição da mesa. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(3) | Código da filial a qual é gerado o log. | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | Número de Orçamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
