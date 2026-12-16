# 📊 Tabela: PCPRODUTPICKING

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | CHAVE PRIMÁRIA (PK) | — |
| CODENDERECO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CAPACIDADE | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| PONTOREPOSICAO | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| TIPOESTRUTURA | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| TIPOENDERECO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| CODENDERECOPTL | VARCHAR2(15) | Código do endereço de estoque Picking To Light | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
