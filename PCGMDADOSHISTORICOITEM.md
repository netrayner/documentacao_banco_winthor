# 📊 Tabela: PCGMDADOSHISTORICOITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da configuracao do historico da parametrização | CHAVE PRIMÁRIA (PK) | [PCGMCONFIGHISTORICOPARAM](PCGMCONFIGHISTORICOPARAM.md) |
| FILTRO | VARCHAR2(7) | Filtro da combinação da meta | CHAVE PRIMÁRIA (PK) | — |
| ITEM | VARCHAR2(50) | Código do item da combinação da meta | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
