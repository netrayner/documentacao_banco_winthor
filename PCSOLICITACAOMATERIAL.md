# 📊 Tabela: PCSOLICITACAOMATERIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMEROSOLICITACAO | NUMBER(10,0) | Número da Solicitação | OPERACIONAL | — |
| DATACRIACAO | DATE | Data da Criação da Solicitação | OPERACIONAL | — |
| DATAAPROVACAO | DATE | Data da Aprovação da Solicitação | OPERACIONAL | — |
| DATAREJEICAO | DATE | Data da Rejeição da Solicitação | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status da Solicitação | OPERACIONAL | — |
| CODFUNCSOLICITANTE | NUMBER(8,0) | Funcionário Solicitante | OPERACIONAL | — |
| CODFUNCBENEFICIADO | NUMBER(8,0) | Funcionário Beneficiado | OPERACIONAL | — |
| CODFUNCAPROVAREJEITA | NUMBER(8,0) | Funcionário Aprovação ou Rejeição | OPERACIONAL | — |
| MOTIVO | VARCHAR2(2000) | Motivo da Solicitação | OPERACIONAL | — |
| DTCANCEL | DATE | Data do cancelamento | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Código do funcionário que cancelou a solicitação | OPERACIONAL | — |
| DATADEVOLUCAO | DATE | Data da devolução | OPERACIONAL | — |
| NUMEROSOLICITACAOORIGEM | NUMBER(10,0) | Número da solicitação de origem | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
