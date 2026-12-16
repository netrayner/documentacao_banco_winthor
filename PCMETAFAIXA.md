# 📊 Tabela: PCMETAFAIXA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(8,0) | Indica o código da meta relacionada. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| TIPOMETA | VARCHAR2(2) | Indica o tipo de meta. | OPERACIONAL | — |
| DTINICIO | DATE | Indica a data de início do período de vigência da pontuação. | OPERACIONAL | — |
| DTFIM | DATE | Indica a data de final do período de vigência da pontuação. | OPERACIONAL | — |
| COLUNA | VARCHAR2(32) | Indica o nome da coluna de meta a que se refere esta pontuação. | OPERACIONAL | — |
| FAIXAINI | NUMBER(12,4) | Indica o % de início desta faixa de pontuação da meta. | OPERACIONAL | — |
| FAIXAFIM | NUMBER(12,4) | Indica o % de final desta faixa de pontuação da meta. | OPERACIONAL | — |
| QTPONTOS | NUMBER(8,2) | Indica a quantidade de pontos ao atingir a meta nesta faixa de pontuação. | OPERACIONAL | — |
| TIPOPREMIO | VARCHAR2(2) | Indica o tipo de premiação. | OPERACIONAL | — |
| CODIGO2 | NUMBER(8,0) | Indica o segundo código da meta relacionada. | OPERACIONAL | — |
| CODMETAC | NUMBER(8,0) | Indica o valor da chave da tabela PCMETAC | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Indica o codigo do RCA | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Indica o codigo do Supervisor | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
