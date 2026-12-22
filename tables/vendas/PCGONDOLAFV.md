# 📊 Tabela: PCGONDOLAFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IMPORTADO | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |
| NUMCONTAGEM | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DTCONTAGEM | DATE | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CGCCLI | VARCHAR2(18) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODCONC | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| HORAINICIAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| HORAFINAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| DTINCLUSAO | DATE | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente que será usado em conjunto com o campo cnpj para identificar o cliente no caso de ter no cadastro mais de um cliente com mesmo cnpj | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração no registro | OPERACIONAL | — |
| NUMVISITA | NUMBER(10,0) | Numero da visita | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
