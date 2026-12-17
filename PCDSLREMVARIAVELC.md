# 📊 Tabela: PCDSLREMVARIAVELC

> **Descrição (Oracle):** Tabela auxiliar apuração remuneração variável ¿ Cabeçalho

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDAPURACAO | NUMBER(8,0) | Identificação apuração remuneração variável. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código filial. | OPERACIONAL | — |
| CODCAMPANHA | NUMBER(8,0) | Código da campanha de remuneração variável. | OPERACIONAL | — |
| MESAPURACAO | NUMBER(6,0) | Mês e Ano de apuração. | OPERACIONAL | — |
| CODFUNCFECHA | NUMBER(8,0) | Código do funcionário responsável pelo fechamento. | OPERACIONAL | — |
| DTFECHAMENTO | DATE | Data de fechamento da apuração. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
