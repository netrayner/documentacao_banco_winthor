# 📊 Tabela: PCORDEMIMPRESSAONF

> **Descrição (Oracle):** Tabela de ordem de impressão de NF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDOC | NUMBER(8,0) | Código do documento informado na PCFILIAL.CODDOCNF. | CHAVE PRIMÁRIA (PK) | — |
| SECAO | VARCHAR2(2) | Indica a seção. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Indica a descrição. | OPERACIONAL | — |
| ORDEM | NUMBER(3,0) | Ordem em que será impresso no DANF-e. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
