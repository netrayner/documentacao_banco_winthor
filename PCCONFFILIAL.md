# 📊 Tabela: PCCONFFILIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONFIG | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODGRUPOFILIAL | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| BLOQJANEIRO | VARCHAR2(1) | Bloqueia mês de Janeiro. | OPERACIONAL | — |
| BLOQFEVEREIRO | VARCHAR2(1) | Bloqueia mês de Fevereiro. | OPERACIONAL | — |
| BLOQMARCO | VARCHAR2(1) | Bloqueia mês de Março. | OPERACIONAL | — |
| BLOQABRIL | VARCHAR2(1) | Bloqueia mês de Abril. | OPERACIONAL | — |
| BLOQMAIO | VARCHAR2(1) | Bloqueia mês de Maio. | OPERACIONAL | — |
| BLOQJUNHO | VARCHAR2(1) | Bloqueia mês de Junho. | OPERACIONAL | — |
| BLOQJULHO | VARCHAR2(1) | Bloqueia mês de Julho. | OPERACIONAL | — |
| BLOQAGOSTO | VARCHAR2(1) | Bloqueia mês de Agosto. | OPERACIONAL | — |
| BLOQSETEMBRO | VARCHAR2(1) | Bloqueia mês de Setembro. | OPERACIONAL | — |
| BLOQOUTUBRO | VARCHAR2(1) | Bloqueia mês de Outubro. | OPERACIONAL | — |
| BLOQNOVEMBRO | VARCHAR2(1) | Bloqueia mês de Novembro. | OPERACIONAL | — |
| BLOQDEZEMBRO | VARCHAR2(1) | Bloqueia mês de Dezembro. | OPERACIONAL | — |
| CODCONFEXERCICIO | NUMBER(8,0) | Código do Exercício | OPERACIONAL | — |
| DTINICIOEXERCICIO | DATE | Data de Início do Exercício Contábil | OPERACIONAL | — |
| DTFIMEXERCICIO | DATE | Data de Fim do Exercício Contábil | OPERACIONAL | — |
| SITUACAOESPECIAL | NUMBER(8,0) | Situação especial do exercício | OPERACIONAL | — |
| DATASITUACAOESPECIAL | DATE | Data da situação especial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
