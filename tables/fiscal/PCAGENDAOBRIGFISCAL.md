# 📊 Tabela: PCAGENDAOBRIGFISCAL

> **Descrição (Oracle):** Agenda de obrigações fiscais

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAGENDA | NUMBER(6,0) | Codigo da Agenda | CHAVE PRIMÁRIA (PK) | — |
| DESCAGENDA | VARCHAR2(40) | Descricao da Agenda | OPERACIONAL | — |
| CODOBRFISCAL | NUMBER(6,0) | Codigo da Obrigação Fiscal | OPERACIONAL | — |
| CONSIDERADIAUTIL | VARCHAR2(1) | Considerar somente dias uteis | OPERACIONAL | — |
| CONSIDERASABADOUTIL | VARCHAR2(1) | Considera sabado dia util | OPERACIONAL | — |
| QTDIASLEMBRETE | NUMBER(3,0) | Enviar recados apartir de que dia | OPERACIONAL | — |
| QTDIASAVISO | NUMBER(2,0) | Enviar recado de quantos em quantos dias | OPERACIONAL | — |
| CONTINUALEMBRETEAPOSVENC | VARCHAR2(1) | Lembrar após o vencimento | OPERACIONAL | — |
| DESCARTARAGENDA | VARCHAR2(1) | Descartar agenda | OPERACIONAL | — |
| MATRICULALANC | NUMBER(8,0) | Matricula do funcionário que lançou agenda | OPERACIONAL | — |
| DATALANC | DATE | Data de lançamento do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
