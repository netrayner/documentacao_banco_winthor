# 📊 Tabela: PCAGENDAPESQUISA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAGENDA | NUMBER(10,0) | Código da Agenda | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| NROSEMANA | NUMBER(1,0) | Nro da semana no mês | OPERACIONAL | — |
| DIASEMANA | NUMBER(1,0) | Nro do dia da semana | OPERACIONAL | — |
| HRINICIO | VARCHAR2(10) | Hora de Início da Pesquisa | OPERACIONAL | — |
| HRFIM | VARCHAR2(10) | Hora de Termino da Pesquisa | OPERACIONAL | — |
| QTMESAS | NUMBER(3,0) | Quantidade de mesas a serem pesquisadas no intervalo de hora inicio/fim | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
