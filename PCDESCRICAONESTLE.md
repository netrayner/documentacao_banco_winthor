# 📊 Tabela: PCDESCRICAONESTLE

> **Descrição (Oracle):** Irá gravar as descrições de terceiros por linha de produto da Nestlé. E servirá como alienação com dados da Nestlé

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCATEGORIA | NUMBER(4,0) | Código da categoria. | CHAVE PRIMÁRIA (PK) | — |
| CODLINHANESTLE | NUMBER(4,0) | Código da linha Nestlé. | CHAVE PRIMÁRIA (PK) | — |
| CODNESTLE | VARCHAR2(15) | Código de produtos terceiros, segmentos, etc. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição de produtos terceiros, segmentos, etc. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
