# 📊 Tabela: PCSTATUSCOBCLI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSTATUSCOB | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| STATUSCOB | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Definir o status da cobrança em produtivo ou improdutivo. | OPERACIONAL | — |
| EXIGEDATA | VARCHAR2(1) | Define se a cobrança exige data de retorno ou não. | OPERACIONAL | — |
| PRIORIDADE | NUMBER(6,0) | Define a prioridade do status de cobrança. | OPERACIONAL | — |
| DIASRETORNO | NUMBER(6,0) | Indica o número de dias de retorno da cobrança. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
