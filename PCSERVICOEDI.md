# 📊 Tabela: PCSERVICOEDI

> **Descrição (Oracle):** Serviços de EDI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSERVICOEDI | NUMBER(6,0) | Código do Serviço de EDI | CHAVE PRIMÁRIA (PK) | — |
| NOMESERVICOEDI | VARCHAR2(20) | Nome do Serviço | OPERACIONAL | — |
| TIPOSERVICO | NUMBER(3,0) | Tipo de Serviço | OPERACIONAL | — |
| GRUPO | VARCHAR2(1) | Grupo | OPERACIONAL | — |
| ULTSEQARQ | NUMBER(6,0) | Última Sequência do Arquivo | OPERACIONAL | — |
| AGRUPAFILIAL | VARCHAR2(1) | Agrupar Filial (S/N). | OPERACIONAL | — |
| CODFILIALPRINCIP | VARCHAR2(2) | Código da Filial Principal. | OPERACIONAL | — |
| INTEGRADORA | NUMBER(6,0) | Código da Integradora | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
