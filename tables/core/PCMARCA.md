# 📊 Tabela: PCMARCA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMARCA | NUMBER(8,0) | Indica o código da marca. | CHAVE PRIMÁRIA (PK) | — |
| MARCA | VARCHAR2(40) | Indica o descrição da marca. | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Indica se a marca esta ativa ou inativa. | OPERACIONAL | — |
| CODADWORDS | VARCHAR2(200) | Código do AdWords | OPERACIONAL | — |
| DESCRICAOECOMMERCE | VARCHAR2(400) | Descrição da marca apresentado no ecommerce | OPERACIONAL | — |
| CODCAMPLOMADEE | VARCHAR2(200) | Código campanha Lomadee | OPERACIONAL | — |
| TITULO | VARCHAR2(200) | Titulo da marca apresentado no ecommerce | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteração do registro. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Código do comprador | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | DATA ALTERACAO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
