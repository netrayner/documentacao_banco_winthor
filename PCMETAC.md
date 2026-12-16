# 📊 Tabela: PCMETAC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(8,0) | Indica o código da meta mensal. | CHAVE PRIMÁRIA (PK) | — |
| DTINICIO | DATE | Indica a data de início da meta mensal. | OPERACIONAL | — |
| DTFIM | DATE | Indica a data final da meta mensal. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Indica a descrição da meta mensal. | OPERACIONAL | — |
| NUMDIASSEMANA | NUMBER(1,0) | Indica o número de dias na semana. | OPERACIONAL | — |
| METODOLOGIA | VARCHAR2(500) | Indica a metodologia de aplicação de campanha. | OPERACIONAL | — |
| TIPOCALCEFETIVACAO | VARCHAR2(1) | Indica o tipo de cálculo de efetivação da meta. | OPERACIONAL | — |
| TIPOMETA | VARCHAR2(2) | Diferencia cada registro pelo tipo de meta | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
