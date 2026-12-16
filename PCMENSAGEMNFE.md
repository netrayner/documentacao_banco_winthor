# 📊 Tabela: PCMENSAGEMNFE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMENSAGEM | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(180) | Sem descrição | OPERACIONAL | — |
| SOLUCAO | CLOB | Gravar o hint de ajuda para solução dos problemas | OPERACIONAL | — |
| REJEICAOSEFAZ | VARCHAR2(1) | Indica se a rejeição é proveniente da SEFAZ ou do DocFiscal. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
