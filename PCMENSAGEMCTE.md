# 📊 Tabela: PCMENSAGEMCTE

> **Descrição (Oracle):** Tabela de mensagens CTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMENSAGEM | NUMBER(10,0) | Código da mensagem | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(180) | Descrição da mensagem | OPERACIONAL | — |
| SOLUCAO | CLOB | Gravar o hint de ajuda para solução dos problemas | OPERACIONAL | — |
| REJEICAOSEFAZ | VARCHAR2(1) | Indica se a rejeição é proveniente da SEFAZ ou do DocFiscal. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
