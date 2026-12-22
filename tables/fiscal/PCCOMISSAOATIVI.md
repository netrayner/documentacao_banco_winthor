# 📊 Tabela: PCCOMISSAOATIVI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFAIXA | NUMBER(8,0) | Código da Faixa de Comissionamento | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(3) | Indica o tipo da comissão por Cliente | OPERACIONAL | — |
| PERCDESCINI | NUMBER(18,6) | Faixa de Desconto Inicial | OPERACIONAL | — |
| PERCDESCFIM | NUMBER(18,6) | Faixa de Desconto Final | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Percentual de Comissão | OPERACIONAL | — |
| CODATIV | NUMBER(6,0) | Código da Atividade | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor | OPERACIONAL | — |
| CODGRUPO | NUMBER(6,0) | Código do Grupo | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| DATA | DATE | Data da Inclusão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
