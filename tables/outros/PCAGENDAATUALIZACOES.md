# 📊 Tabela: PCAGENDAATUALIZACOES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | VARCHAR2(4) | Código da rotina para agendamento automático. | CHAVE PRIMÁRIA (PK) | — |
| DATAINICIAL | DATE | Data inicial do agendamento automático. | OPERACIONAL | — |
| DATAFINAL | DATE | Data final agendamento automático. | OPERACIONAL | — |
| PERIODICIDADE | NUMBER(4,0) | Periodicidade de dias agendamento automático. | CHAVE PRIMÁRIA (PK) | — |
| HORAINICIO | VARCHAR2(8) | Hora de início da atualização automática. | OPERACIONAL | — |
| FECHADIAATUAL | VARCHAR2(1) | Fechamento no dia atual | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
