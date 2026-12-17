# 📊 Tabela: PCITENSREGRACONTABIL

> **Descrição (Oracle):** Tabela de Cadastro das regras contábeis (Detalhe).

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREGRA | NUMBER(10,0) | Indica o código controle. | CHAVE PRIMÁRIA (PK) | — |
| CODREDUZIDO_PC | VARCHAR2(40) | Indica o código reduzido da conta contábil. | CHAVE PRIMÁRIA (PK) | — |
| FORMULAS | VARCHAR2(500) | Indica o fórmula para contabilização. | OPERACIONAL | — |
| NATUREZA | VARCHAR2(1) | Indica o natureza da contabilizacao. | CHAVE PRIMÁRIA (PK) | — |
| TOTALIZAVALOR | VARCHAR2(1) | Indica se o valor será totalizado. | OPERACIONAL | — |
| CODHISTORICO | NUMBER(4,0) | Indica o código do histórico. | OPERACIONAL | — |
| HISTCOMPLREGRA | VARCHAR2(200) | Indica o histórico complementar. | OPERACIONAL | — |
| CODFILIALLANCTO | VARCHAR2(20) | Define qual será a filial à qual será atribuida o lançamento contábil na contabilização. | OPERACIONAL | — |
| DOCUMENTO | VARCHAR2(40) | Indica o documento referente à movimentação contábil. | OPERACIONAL | — |
| CONTABILIZACENTRORECEITA | VARCHAR2(1) | Informar se a partida contabilizará centro de receita | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
