# 📊 Tabela: PCMONITORVENDA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Indice o código do monitor de venda. | CHAVE PRIMÁRIA (PK) | — |
| PERCOM | NUMBER(8,4) | Indice o percentual de comissão. | OPERACIONAL | — |
| NOME | VARCHAR2(60) | Indica o nome do monitor. | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Indica o código do supervisor do monitor. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
