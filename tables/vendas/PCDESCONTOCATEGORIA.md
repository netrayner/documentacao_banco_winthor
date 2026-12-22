# 📊 Tabela: PCDESCONTOCATEGORIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da campanha de desconto | OPERACIONAL | — |
| SEQ | NUMBER(10,0) | IDENTIFICADOR DA FAIXA DE DESCONTO | OPERACIONAL | — |
| TIPO | VARCHAR2(100) | Tipo de regra de desconto | OPERACIONAL | — |
| TIPOVALOR | NUMBER(12,6) | Valor da regra de desconto | OPERACIONAL | — |
| PERCDESC | NUMBER(12,6) | percentual de desconto | OPERACIONAL | — |
| INICIOINTERVALO | NUMBER(12,6) | Início do intervalo de desconto | OPERACIONAL | — |
| FIMINTERVALO | NUMBER(12,6) | Fim do intervalo de desconto | OPERACIONAL | — |
| EMBALAGEM_UNICA | VARCHAR2(1) | Indica se a campanha valida a unidade comum entre os produtos | OPERACIONAL | — |
| UNIDADE_EMBALAGEM | VARCHAR2(2) | Indica qual a unidade comum entre todos os produtos | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
