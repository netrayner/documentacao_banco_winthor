# 📊 Tabela: PCIMPRETIQCOLETOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAUXILIAR | NUMBER(16,0) | Código da Embalagem. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do funcionário. | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| QTEMISSAOETIQ | NUMBER(8,0) | Quantidade de etiquetas. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
