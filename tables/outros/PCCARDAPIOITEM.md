# 📊 Tabela: PCCARDAPIOITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODITEM | NUMBER(6,0) | Codigo do Item | CHAVE PRIMÁRIA (PK) | — |
| CODCARDAPIO | NUMBER(6,0) | Cod.Cardapio | CHAVE ESTRANGEIRA (FK) | [PCCARDAPIO](PCCARDAPIO.md) |
| CODGRUPO | NUMBER(6,0) | Codigo Grupo | CHAVE ESTRANGEIRA (FK) | [PCCARDAPIOGRUPO](PCCARDAPIOGRUPO.md) |
| CODPROD | NUMBER(6,0) | Cod.Produto | CHAVE ESTRANGEIRA (FK) | [PCPRODUT](../core/PCPRODUT.md) |
| ORDEM | NUMBER(4,0) | Ordem de Apresentação | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Cod.Barras Embalagem | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
