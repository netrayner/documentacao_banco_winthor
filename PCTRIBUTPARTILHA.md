# 📊 Tabela: PCTRIBUTPARTILHA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODST | NUMBER(4,0) | Código da figura tributária | CHAVE PRIMÁRIA (PK) | — |
| UF | VARCHAR2(2) | UF do estado de destino da partilha | CHAVE PRIMÁRIA (PK) | — |
| CODSTPARTILHA | NUMBER(4,0) | Figura tributária do estado destino da partilha | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
