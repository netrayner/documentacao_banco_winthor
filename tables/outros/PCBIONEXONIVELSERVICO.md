# 📊 Tabela: PCBIONEXONIVELSERVICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPO | VARCHAR2(5) | Tipo de nível de serviço | OPERACIONAL | — |
| TOKEN | NUMBER(10,0) | Token para validação | OPERACIONAL | — |
| ARQUIVO | CLOB | Arquivo a ser validado no nível de serviço | OPERACIONAL | — |
| PROCESSADO | VARCHAR2(1) | Identificador de processamento | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTULTPROCESSAMENTO | DATE | Data do último processamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
