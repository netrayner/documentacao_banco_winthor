# 📊 Tabela: PCLAYOUTINTEGRATOKENDOPERLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| LAYOUT | NUMBER(6,0) | Código do Layout | CHAVE PRIMÁRIA (PK) | — |
| SEQVERSAO | NUMBER(6,0) | Sequência da Versão | CHAVE PRIMÁRIA (PK) | — |
| TIPOREQUISICAO | VARCHAR2(4) | Tipo de Requisição | CHAVE PRIMÁRIA (PK) | — |
| INTEGRADORA | NUMBER(6,0) | Código da Integradora | CHAVE PRIMÁRIA (PK) | — |
| DATAGERACAO | DATE | Data da Geração | OPERACIONAL | — |
| DATAVALIDADE | DATE | Data de Validade | OPERACIONAL | — |
| CONTEUDO | VARCHAR2(4000) | Texto do Contúdo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
