# 📊 Tabela: PCTIPOORDEMSERVICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTIPO | NUMBER(6,0) | Indica o código do típo da ordem de serviço. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Indica a descrição da ordem de serviço. | OPERACIONAL | — |
| GERARCONTRECEBERSERVICO | VARCHAR2(1) | Gerar contas a receber Serviços prestados. | OPERACIONAL | — |
| GERARCONTRECEBERPRODUTO | VARCHAR2(1) | Gerar contas a receber produtos utilizados. | OPERACIONAL | — |
| PARTICIPANTECLIENTE | VARCHAR2(1) | Participante cliente. | OPERACIONAL | — |
| PARTICIPANTERCA | VARCHAR2(1) | Participante RCA. | OPERACIONAL | — |
| PARTICIPANTESUPERVISOR | VARCHAR2(1) | Participante supervisor. | OPERACIONAL | — |
| OSCOMODATO | VARCHAR2(1) | Campo para definir se o tipo de serviço é de uma ordem de serviço de comodato | OPERACIONAL | — |
| PERMITEFATOSABERTA | VARCHAR2(1) | Campo para definir se é permitido Faturar Ordens de serviços que estão com o status ¿Aberta¿ | OPERACIONAL | — |
| GERAREMESSCOMODATO | VARCHAR2(1) | Campo para definir que ao faturar a Ordem de serviço deve ser gerada uma nota de remessa de comodato | OPERACIONAL | — |
| ALTERASTATUSOS | VARCHAR2(1) | Alterar automaticamente o status da OS no faturamento | OPERACIONAL | — |
| PARTICIPANTEFUNC | VARCHAR2(1) | Participante de funcionario | OPERACIONAL | — |
| GERARNOTATV1 | VARCHAR2(1) | Gerar nota fiscal TV1 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
