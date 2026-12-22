# 📊 Tabela: PCLOGDADOSPESSOAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA_REGISTRO | DATE | Data atual da gravação do log | OPERACIONAL | — |
| DATA_REQUISICAO | DATE | Data da requisição do dados da pessoa | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(1500) | Descrição do log | OPERACIONAL | — |
| DADOS_ANTERIOR | CLOB | Dados anterior a alteração | OPERACIONAL | — |
| DADOS_ATUAL | CLOB | Dados após a alteração | OPERACIONAL | — |
| CODIGO_CADASTRO | VARCHAR2(50) | Código do cadastro do registro alterado | OPERACIONAL | — |
| TABELA | VARCHAR2(60) | Nome da tabela em que o registro foi alterado | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Código da matrícula do usuário que alterou os dados | OPERACIONAL | — |
| ROTINA | VARCHAR2(10) | Código da rotina que alterou os dados | OPERACIONAL | — |
| HASH | VARCHAR2(64) | Hash de integridade dos valores | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
