# 📊 Tabela: PCFAIXASCONTABEIS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFAIXACONTABIL | NUMBER(10,0) | Código da faixa contabil | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(80) | Descrição da faixa contabil | OPERACIONAL | — |
| VALORMENOR | NUMBER(18,2) | Valor que indica prejuizo da faixa | OPERACIONAL | — |
| VALORINTERINI | NUMBER(18,2) | Valor que indica o valor inicial da faixa aceitavel | OPERACIONAL | — |
| VALORINTERFIM | NUMBER(18,2) | Valor que indica o valor final da faixa aceitavel | OPERACIONAL | — |
| VALORMAIOR | NUMBER(18,2) | Valor que indica o começo do valor ideal da faixa | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Status que indica se a faixa está ativa ou não. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
