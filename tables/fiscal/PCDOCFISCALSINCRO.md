# 📊 Tabela: PCDOCFISCALSINCRO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(7,0) | Código do Serviço | CHAVE PRIMÁRIA (PK) | — |
| SERVICO | VARCHAR2(30) | Nome do serviço no DocFiscal | OPERACIONAL | — |
| DATAHORA | DATE | Data e hora do sincronismo | OPERACIONAL | — |
| DATAHORAANT | DATE | Data e hora do sincronismo anterior | OPERACIONAL | — |
| STATUS | VARCHAR2(30) | Status do sincronismo | OPERACIONAL | — |
| RETORNOERRO | VARCHAR2(255) | Retorno do erro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
