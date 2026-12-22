# 📊 Tabela: PCRECEITAOP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOP | NUMBER(10,0) | Código da ordem de produção | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| DTAGENDAMENTO | DATE | Data de agendamento | OPERACIONAL | — |
| DTINICIALIZACAO | DATE | Data inicilaização da ordem de produção | OPERACIONAL | — |
| DTFINALIZACAO | DATE | Data finalização da ordem de produção | OPERACIONAL | — |
| DTCANCELADO | DATE | Data de cancelamento | OPERACIONAL | — |
| MOTIVOCANCELADO | VARCHAR2(500) | Motivo do cancelamento da ordem de produção | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |
| CODUSUARIOCAN | NUMBER(8,0) | Código do usuário que cancelou | OPERACIONAL | — |
| QTPRODUZIDO | NUMBER(22,6) | Quantidade produzido | OPERACIONAL | — |
| CODUSUARIOEST | NUMBER(8,0) | Código do usuário que estorno a produção | OPERACIONAL | — |
| DTESTORNADO | DATE | Data de estorno da produção | OPERACIONAL | — |
| MOTIVOESTORNO | VARCHAR2(500) | Motivo do estorno da produção | OPERACIONAL | — |
| NUMOPORIGEM | NUMBER(10,0) | Código do usuário que estorno a produção | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
