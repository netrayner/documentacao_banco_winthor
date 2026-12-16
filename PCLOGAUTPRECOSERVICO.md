# 📊 Tabela: PCLOGAUTPRECOSERVICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | No campo será gravado a data de autorização da redução do preço do serviço. | OPERACIONAL | — |
| MATRICULACONECTADO | NUMBER(8,0) | No campo será gravado o código do usuário que estará solicitando a autorização. | OPERACIONAL | — |
| MATRICULAPERMISSAO | NUMBER(8,0) | No campo será gravado o código do usuário que estará concedendo a permissão. | OPERACIONAL | — |
| NUMOS | NUMBER(6,0) | No campo será gravado o número da ordem de serviço que foi concedido a autorização para reduzir o preço. | OPERACIONAL | — |
| NUMOSSERVICO | NUMBER(6,0) | No campo será gravado o número do serviço da ordem serviço que foi conedido a autorização para reduzir o preço. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
