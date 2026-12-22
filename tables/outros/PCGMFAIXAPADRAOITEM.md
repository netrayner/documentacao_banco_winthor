# 📊 Tabela: PCGMFAIXAPADRAOITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código do item da faixa padrão | CHAVE PRIMÁRIA (PK) | [PCGMFAIXAPADRAO](PCGMFAIXAPADRAO.md) |
| ORDEM | NUMBER(10,0) | Ordem do item na faixa padrão | CHAVE PRIMÁRIA (PK) | — |
| PERCINICIAL | NUMBER(8,2) | Percentual inicial do item | OPERACIONAL | — |
| PERCFINAL | NUMBER(8,2) | Percentual final do item | OPERACIONAL | — |
| PESO | NUMBER(8,3) | Peso do item | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
