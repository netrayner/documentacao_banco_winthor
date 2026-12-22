# 📊 Tabela: PCGMPREMIOCOMB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da combinação | CHAVE PRIMÁRIA (PK) | — |
| CODPREMIO | NUMBER(10,0) | Código do prêmio | CHAVE ESTRANGEIRA (FK) | [PCGMPREMIO](PCGMPREMIO.md) |
| CODPARAMCOMB | NUMBER(10,0) | Código da combinação da parametrização do prêmio | CHAVE ESTRANGEIRA (FK) | [PCGMPARAMCOMB](PCGMPARAMCOMB.md) |
| GATILHO | VARCHAR2(1) | Se combinação é gatilho para outras combinações no mesmo prêmio | OPERACIONAL | — |
| PESO | NUMBER(6,3) | Peso do indicador | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
