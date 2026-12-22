# 📊 Tabela: PCARQUIVOSGERADOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial que gerou o arquivo | OPERACIONAL | — |
| TIPOARQUIVO | VARCHAR2(20) | Responsável por identificar o arquivo que foi gerado. | OPERACIONAL | — |
| DTINICIAL | DATE | Responsável por armazenar a Data Inicial selecionada no momento de gerar o arquivo. | OPERACIONAL | — |
| DTFINAL | DATE | Responsável por armazenar a Data Final selecionada no momento de gerar o arquivo. | OPERACIONAL | — |
| DTGERACAO | DATE | Responsável por armazenar a Data que o arquivo foi gerado | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário que gerou o arquivo. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
