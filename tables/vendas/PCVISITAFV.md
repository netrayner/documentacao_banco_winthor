# 📊 Tabela: PCVISITAFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMOTIVO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| HORAINICIAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOINICIAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| HORAFINAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOFINAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| ASSUNTO | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| CGCCLI | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| IMPORTADO | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |
| DTINCLUSAO | DATE | Grava Data e Hora da Última Importação. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente que será usado em conjunto com o campo cnpj para identificar o cliente no caso de ter no cadastro mais de um cliente com mesmo cnpj | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração no registro | OPERACIONAL | — |
| CODROTA | NUMBER(3,0) | Codigo da Rota | OPERACIONAL | — |
| LONGITUDE | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| LATITUDE | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
