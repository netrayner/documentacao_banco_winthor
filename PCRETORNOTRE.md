# 📊 Tabela: PCRETORNOTRE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador da tabela | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(100) | TIPO DA MENSAGEM DOSISTEMA EXTERNO | OPERACIONAL | — |
| ENVIADO | VARCHAR2(100) | Identifica se a mensagem foi enviada | OPERACIONAL | — |
| IDMENSAGEM | VARCHAR2(100) | ID da mensagem do sistema externo | OPERACIONAL | — |
| CODIGO | NUMBER(10,0) | Código a ser retornado para o sistema externo | OPERACIONAL | — |
| IDVIAGEM | NUMBER(10,0) | Identificador da viagem do sistema externo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
