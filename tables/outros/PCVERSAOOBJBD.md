# 📊 Tabela: PCVERSAOOBJBD

> **Descrição (Oracle):** Tabela de versionamento de objetos no banco de dados.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOMEOBJETO | VARCHAR2(50) | Nome do objeto no banco de dados. | CHAVE PRIMÁRIA (PK) | — |
| VERSAOPC | NUMBER(10,0) | Versão da rotina de atualização de objetos atual. | OPERACIONAL | — |
| VERSAOCLIENTE | NUMBER(10,0) | Versão da rotina de atualização de objetos no cliente. | OPERACIONAL | — |
| VALIDAROBJ | VARCHAR2(1) | Validar versionamento de objeto do banco de dados. | OPERACIONAL | — |
| MSGALERTA | VARCHAR2(2000) | Mensagem de alerta para atualização do objeto no banco de dados. | OPERACIONAL | — |
| DTATUALIZACAOPC | DATE | Data da atualização do registro feito pela 560. | OPERACIONAL | — |
| DTATUALIZACAOCLIENTE | DATE | Data da atualização do registro feito pelas rotinas de atualização de objeto no banco de dados. | OPERACIONAL | — |
| VALIDACAOOBRIGATORIA | VARCHAR2(1) | Define se a validação de versionamento de objetos do banco de dados é obrigatoria. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
