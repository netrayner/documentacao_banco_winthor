# 📊 Tabela: PCCARREGAGRUP

> **Descrição (Oracle):** Tabela de itens de carregamento agrupados

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCAR | NUMBER(10,0) | Número carregamento. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código produto. | CHAVE PRIMÁRIA (PK) | — |
| TIPOAGRUP | VARCHAR2(10) | Tipo agrupamento. | CHAVE PRIMÁRIA (PK) | — |
| CODAGRUP | VARCHAR2(100) | Código agrupamento. | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(20,6) | Quantidade. | OPERACIONAL | — |
| QTSEPARADA | NUMBER(20,6) | Quantidade separada. | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Código conferente. | OPERACIONAL | — |
| CODFUNCSEPARADOR | NUMBER(8,0) | Código separador. | OPERACIONAL | — |
| CODFUNCEMBALADOR | NUMBER(8,0) | Código embalador. | OPERACIONAL | — |
| DTINICIOCHECKOUT | DATE | Data início checkout. | OPERACIONAL | — |
| DTFIMCHECKOUT | DATE | Data fim checkout. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
