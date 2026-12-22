# 📊 Tabela: PCLOGVERSAOOBJBD

> **Descrição (Oracle):** Log de utilização de rotinas com objetos do banco de dados desatualizado.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(6,0) | Código da rotina que foi executada sem a atualização do objeto. | CHAVE ESTRANGEIRA (FK) | [PCROTINA](PCROTINA.md) |
| MATRICULA | NUMBER(8,0) | Código do usuário que executou a rotina sem a atualização. | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| NOMEOBJETO | VARCHAR2(30) | Nome do objeto no banco de dados. | OPERACIONAL | — |
| VERSAOPC | NUMBER(10,0) | Versão da rotina de atualização de objetos atual. | OPERACIONAL | — |
| VERSAOCLIENTE | NUMBER(10,0) | Versão da rotina de atualização de objetos no cliente. | OPERACIONAL | — |
| DTREGISTRO | TIMESTAMP(6) | Data/Hora de geração do log. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
