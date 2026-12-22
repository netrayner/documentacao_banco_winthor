# 📊 Tabela: PCGMPREMIONIVEL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da combinação | CHAVE PRIMÁRIA (PK) | [PCGMPREMIOCOMB](PCGMPREMIOCOMB.md) |
| ORDEM | NUMBER(10,0) | Ordem da sequencia dos niveis | CHAVE PRIMÁRIA (PK) | — |
| PERCINICIAL | NUMBER(8,2) | Percentual inicial | OPERACIONAL | — |
| PERCFINAL | NUMBER(8,2) | Percentual final | OPERACIONAL | — |
| PESO | NUMBER(6,3) | Peso do nivel | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
