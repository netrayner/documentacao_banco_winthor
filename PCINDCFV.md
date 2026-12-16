# 📊 Tabela: PCINDCFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODINDENIZ | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CGCCLI | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMPEDRCA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| TIPOINDENIZ | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| IMPORTADO | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |
| DTINCLUSAO | DATE | Grava Data e Hora da Última Importação. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente que será usado em conjunto com o campo cnpj para identificar o cliente no caso de ter no cadastro mais de um cliente com mesmo cnpj | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração no registro | OPERACIONAL | — |
| NUMINDENIZ | NUMBER(10,0) | Número da indenização gravada na pcindc. | OPERACIONAL | — |
| RETORNO | NUMBER(4,0) | Flag utilizado pelos fornecedores de FV. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
