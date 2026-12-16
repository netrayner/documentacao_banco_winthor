# 📊 Tabela: PCPRESTPAF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTEMISSAO | DATE | Data do pagamento | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(4) | Código da filial | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Número do caixa fiscal | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de série do ECF | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da cobrança | CHAVE PRIMÁRIA (PK) | — |
| VALOR | NUMBER(12,2) | Valor do pagamento | OPERACIONAL | — |
| TIPODOC | NUMBER(1,0) | Tipo do documento do PAF (1 - ECF/ 2 - Comp Não Fiscal/ 3 - NF) | CHAVE PRIMÁRIA (PK) | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
