# 📊 Tabela: PCORDEMSERVICOPARTICIP

> **Descrição (Oracle):** Tabela de Resposta (PCORDEMSERVICOPARTICIP)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOS | NUMBER(6,0) | India o número da Ordem de Serviço | CHAVE PRIMÁRIA (PK) | — |
| CODIGO | NUMBER(6,0) | Indica a matricula do particpante. | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(1) | Indica o tipo do participante. | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do cliente. | OPERACIONAL | — |
| COMENTARIO | VARCHAR2(500) | Comentário para o participante. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
