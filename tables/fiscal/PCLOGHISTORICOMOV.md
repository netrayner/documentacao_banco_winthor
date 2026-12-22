# 📊 Tabela: PCLOGHISTORICOMOV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLOG | NUMBER(8,0) | Código do Log. | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(1) | Tipo de movimentação (E/S). | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| DTINICIO | DATE | Data inicial de geração. | OPERACIONAL | — |
| DTFIM | DATE | Data final de geração. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Codigo do produto. | OPERACIONAL | — |
| SOMENTENAOGERADOS | VARCHAR2(1) | Somente os registro não gerados anteriormente. | OPERACIONAL | — |
| DATAGERACAO | DATE | Data da geração. | OPERACIONAL | — |
| TERMINAL | VARCHAR2(200) | Terminal de execução. | OPERACIONAL | — |
| OS_USUARIO | VARCHAR2(30) | Usuário do sistema operacional. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
