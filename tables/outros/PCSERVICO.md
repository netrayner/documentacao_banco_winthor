# 📊 Tabela: PCSERVICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSERVICO | NUMBER(10,0) | Código identificador do serviço | CHAVE PRIMÁRIA (PK) | — |
| IDSERVICO | VARCHAR2(255) | Identificador de fornecedor do serviço | OPERACIONAL | — |
| NOME | VARCHAR2(255) | Nome do serviço | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(255) | Descrição do serviço | OPERACIONAL | — |
| MODELOPRECIFICACAO | VARCHAR2(255) | Modelo de precificação do serviço | OPERACIONAL | — |
| PRECO | VARCHAR2(255) | Preço ofertado para aquisição do serviço | OPERACIONAL | — |
| DATAVALIDADE | DATE | Data de validade do preço ofertado | OPERACIONAL | — |
| ADQUIRIDO | CHAR(1) | Se o serviço foi adquirido, será igual a "S". Caso contrário "N" | OPERACIONAL | — |
| UTILIZADO | CHAR(1) | Se o serviço foi utilizado, será igual a "S". Caso contrário "N" | OPERACIONAL | — |
| OFERTAEXPIROU | CHAR(1) | Se o preço ofertado está expirado, , será igual a "S". Caso contrário "N" | OPERACIONAL | — |
| TIPOSERVICO | VARCHAR2(255) | Tipo de serviço adquirido | OPERACIONAL | — |
| DATAAQUISICAO | DATE | Data da aquisição do serviço | OPERACIONAL | — |
| QUANTIDADE | NUMBER(10,0) | Quantidade de registros adquiridos | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
