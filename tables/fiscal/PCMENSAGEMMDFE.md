# 📊 Tabela: PCMENSAGEMMDFE

> **Descrição (Oracle):** Tabela de mensagens MDF-e

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMENSAGEM | NUMBER(6,0) | Código da mensagem | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(300) | Solução da mensagem | OPERACIONAL | — |
| SOLUCAO | CLOB | Sem descrição | OPERACIONAL | — |
| REJEICAOSEFAZ | VARCHAR2(1) | Indica se a rejeição é proveniente da SEFAZ ou do DocFiscal. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
