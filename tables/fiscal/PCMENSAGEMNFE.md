# 📊 Tabela: PCMENSAGEMNFE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMENSAGEM | NUMBER(6,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(300) | Descricao coluna DESCRICAO | OPERACIONAL | — |
| SOLUCAO | CLOB | Gravar o hint de ajuda para solução dos problemas | OPERACIONAL | — |
| REJEICAOSEFAZ | VARCHAR2(1) | Indica se a rejeição é proveniente da SEFAZ ou do DocFiscal. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
