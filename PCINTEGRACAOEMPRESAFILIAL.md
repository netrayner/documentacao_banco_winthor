# 📊 Tabela: PCINTEGRACAOEMPRESAFILIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOME | VARCHAR2(255) | Nome da filial. | OPERACIONAL | — |
| ID | NUMBER(10,0) | Chave primária da tabela. | CHAVE PRIMÁRIA (PK) | — |
| CODEMPRESAFILIAL | VARCHAR2(255) | Código da filial. | OPERACIONAL | — |
| CODFILIALEXTERNO | VARCHAR2(255) | Código externo da filial. | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Indica se a filial está ativa ou não. | OPERACIONAL | — |
| URLBASE | VARCHAR2(512) | URL base da filial. | OPERACIONAL | — |
| REFRESHTOKEN | CLOB | Refhesh Token da filial. | OPERACIONAL | — |
| ACCESSTOKEN | CLOB | Access Token da filial. | OPERACIONAL | — |
| ACCESSTOKENEXPIRESINT | NUMBER(10,0) | Tempo de expiração do token. | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação do registro. | OPERACIONAL | — |
| DTATUALIZACAO | DATE | Data de atualização do registro. | OPERACIONAL | — |
| DTSOLICITACAOTOKEN | DATE | Data de solicitação do token. | OPERACIONAL | — |
| IDEMPRESA | NUMBER(10,0) | Chave estrangeira para a tabela PCINTEGRACAODADOSEMPRESA. | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAODADOSEMPRESA](PCINTEGRACAODADOSEMPRESA.md) |

---
*Documentação gerada automaticamente.*
