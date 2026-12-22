# 📊 Tabela: PCMALHAAGENDAMENTOROT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMLHAGENROTINA | NUMBER(6,0) | Código de identificação da rotina agendada | OPERACIONAL | — |
| CODMALHAAGENDAMENTO | NUMBER(6,0) | Código de identificação do agendamento | OPERACIONAL | — |
| CODMALHAROTINAS | NUMBER(6,0) | Código de identificação da rotina na malha | OPERACIONAL | — |
| TIMEZONE | TIMESTAMP(6) | Timezone  que é executada na rotina | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| DATAHORAAGENDAMENTO | TIMESTAMP(6) | Hora prevista para ser iniciada a execução | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
