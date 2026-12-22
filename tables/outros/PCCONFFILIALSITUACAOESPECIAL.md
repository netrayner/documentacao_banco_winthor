# 📊 Tabela: PCCONFFILIALSITUACAOESPECIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONFEXERCICIO | NUMBER(8,0) | Código do Exercício Contábil | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano do Exercício Contábil | OPERACIONAL | — |
| CODGRUPOFILIAL | NUMBER(5,0) | Código do Grupo de Filiais do Exercício Contábil | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| SITUACAOESPECIAL | NUMBER(8,0) | Indicador de Situação Especial e Outros Eventos (conforme manual SPED ECF) | OPERACIONAL | — |
| DATASITUACAOESPECIAL | DATE | Data da situação especial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
