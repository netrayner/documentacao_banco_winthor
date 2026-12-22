# 📊 Tabela: PCTERMOUSOSERVICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTERMOUSO | NUMBER(10,0) | Código de identificação do termo de uso | CHAVE PRIMÁRIA (PK) | — |
| CNPJ | VARCHAR2(50) | CNPJ | OPERACIONAL | — |
| USUARIOLOGADO | VARCHAR2(50) | Email do usuário que executou a operação | OPERACIONAL | — |
| DATA | DATE | Data da execução da operação | OPERACIONAL | — |
| TIPOSERVICO | VARCHAR2(255) | Para qual tipo de serviço o termo de uso foi respondido | OPERACIONAL | — |
| DESTINO | VARCHAR2(255) | Quem vai usar este serviço | OPERACIONAL | — |
| ACEITO | CHAR(1) | Se o termo de uso foi aceito ou não | OPERACIONAL | — |
| ARQUIVO | CLOB | Arquivo do termo de uso | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
