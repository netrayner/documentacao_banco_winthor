# 📊 Tabela: PCIMPORTACAOSSCC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBONUS | NUMBER(6,0) | Número Bônus | OPERACIONAL | — |
| NUMNF | NUMBER(10,0) | Número NF | OPERACIONAL | — |
| SERIE | VARCHAR2(5) | Série NF | OPERACIONAL | — |
| CNPJ_EMISSOR | VARCHAR2(18) | Cnpj emissor NF | OPERACIONAL | — |
| DATA_IMPORTACAO | DATE | Data de importação do arquivo xml sscc | OPERACIONAL | — |
| ARQUIVO | VARCHAR2(60) | Nome do arquivo de importação do arquivo xml sscc | OPERACIONAL | — |
| ID_GRUPO_CAIXA | VARCHAR2(14) | ID do grupo de caixa importado | OPERACIONAL | — |
| ID_CAIXA | VARCHAR2(20) | ID da caixa importada | OPERACIONAL | — |
| CONFERIDO | VARCHAR2(1) | Identificador se a caixa já foi conferida | OPERACIONAL | — |
| USUARIO_IMPORTACAO | NUMBER(4,0) | Usuário que importou o arquivo | OPERACIONAL | — |
| USUARIO_CANCELAMENTO | NUMBER(4,0) | Usuário que realizou o cancelamento da importação | OPERACIONAL | — |
| DATA_CANCELAMENTO | DATE | Data em que foi cancelada a importação | OPERACIONAL | — |
| OBS | VARCHAR2(200) | Observação da divergência encontrada na conferência | OPERACIONAL | — |
| COD_MOTIVO_DIV | NUMBER(4,0) | Código de motivo da divergência | OPERACIONAL | — |
| SEQ_CAIXA | NUMBER(4,0) | Sequência da caixa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
