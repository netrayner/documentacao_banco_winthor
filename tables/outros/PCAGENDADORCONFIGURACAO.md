# 📊 Tabela: PCAGENDADORCONFIGURACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAGENDADORCONFIGURACAO | NUMBER(10,0) | Identificador da tabela. | CHAVE PRIMÁRIA (PK) | — |
| CODAGENDADORMALHA | NUMBER(10,0) | Código da malha de agendamento | OPERACIONAL | — |
| CRON | VARCHAR2(20) | Configuração de periodicidade | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação da configuração do agendamento | OPERACIONAL | — |
| EXECUCAOMANUAL | VARCHAR2(1) | Configuração para executar manualmente o agendamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
