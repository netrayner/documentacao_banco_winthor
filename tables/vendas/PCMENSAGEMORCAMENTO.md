# 📊 Tabela: PCMENSAGEMORCAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMENSAGEM | NUMBER(4,0) | Código da mensagem | CHAVE PRIMÁRIA (PK) | — |
| MENSAGEM | VARCHAR2(500) | Descrição da mensagem | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
