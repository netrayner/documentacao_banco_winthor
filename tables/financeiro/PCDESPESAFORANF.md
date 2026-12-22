# 📊 Tabela: PCDESPESAFORANF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDESPESA | NUMBER(8,0) | Código da despesa fora da nota | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSENT | NUMBER(10,0) | Transação da nota de entrada | OPERACIONAL | — |
| HISTORICO | VARCHAR2(200) | Historico da despesa | OPERACIONAL | — |
| HISTORICO2 | VARCHAR2(200) | Complemento do historico da despesa | OPERACIONAL | — |
| LOCALIZACAO | VARCHAR2(20) | Localização da despesa | OPERACIONAL | — |
| CODFORNEC | NUMBER(8,0) | Código do fornecedor da despesa | OPERACIONAL | — |
| CODCONT | NUMBER(10,0) | Código da conta contábil da despesa | OPERACIONAL | — |
| VLDESPESA | NUMBER(18,6) | Valor da despesa a ser distribuida | OPERACIONAL | — |
| VLTOTALNFS | NUMBER(18,6) | Valor total das notas que compoe a despesa | OPERACIONAL | — |
| PESOTOTALNFS | NUMBER(18,6) | Peso total das notas que compoe a despesa | OPERACIONAL | — |
| FORMARATEIO | VARCHAR2(1) | Forma de rateio da despesa, peso ou valor | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
