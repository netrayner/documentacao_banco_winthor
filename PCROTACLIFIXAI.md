# 📊 Tabela: PCROTACLIFIXAI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTAFIXA | NUMBER(8,0) | Código da rota faixa cliente | OPERACIONAL | — |
| CODCLI | NUMBER(8,0) | Código do cliente | OPERACIONAL | — |
| SEQUENCIA | NUMBER(8,0) | Seqüência da faixa cadastrada | OPERACIONAL | — |
| DIASEMANA | VARCHAR2(1) | Dia da semana | OPERACIONAL | — |
| HORA | VARCHAR2(2) | Hora | OPERACIONAL | — |
| MIN | VARCHAR2(2) | Minuto | OPERACIONAL | — |
| MES | VARCHAR2(2) | Mês do ano | OPERACIONAL | — |
| SEMANA | VARCHAR2(1) | Semana do mês | OPERACIONAL | — |
| METAVENDA | NUMBER(12,2) | Meta de venda | OPERACIONAL | — |
| OBS | VARCHAR2(150) | Observação do item da rota cadastrada | OPERACIONAL | — |
| CODCOMPROMISSO | NUMBER(9,0) | Sem descrição | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
