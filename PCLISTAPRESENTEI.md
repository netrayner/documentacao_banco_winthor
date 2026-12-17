# 📊 Tabela: PCLISTAPRESENTEI

> **Descrição (Oracle):** Tabela de Itens da lista de presente

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMLISTA | NUMBER(6,0) | Número de Identificação da Lista | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(5,0) | Número Sequencial do item | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Codigo Auxiliar | CHAVE PRIMÁRIA (PK) | — |
| QTITENS | NUMBER(10,2) | Quantidade de Itens | OPERACIONAL | — |
| OBS | VARCHAR2(4000) | Observação do Item | OPERACIONAL | — |
| QTITENSVENDIDOS | NUMBER(10,2) | Quantidade de Itens Vendidos | OPERACIONAL | — |
| QTITENSDEVOL | NUMBER(10,2) | QUANTIDADE DE ITENS DEVOLVIDOS DA LISTA DE PRESENTE | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
