# 📊 Tabela: PCVARIAVELLAYOUTBANCARIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Codigo de sequencia | CHAVE PRIMÁRIA (PK) | — |
| CODVARIAVEL | NUMBER(10,0) | Codigo da variavel | CHAVE ESTRANGEIRA (FK) | [PCVARIAVELBANCARIA](PCVARIAVELBANCARIA.md) |
| CODLAYOUT | NUMBER(10,0) | Codigo do layout | CHAVE ESTRANGEIRA (FK) | [PCLAYOUTBANCARIO](PCLAYOUTBANCARIO.md) |
| POSICAOINICIAL | NUMBER(4,0) | Posicao inicial | OPERACIONAL | — |
| POSICAOFINAL | NUMBER(4,0) | Posicao final | OPERACIONAL | — |
| VALOR | VARCHAR2(50) | Valor Da variavel | OPERACIONAL | — |
| CODIGO_REGISTRO | NUMBER(10,0) | Codigo do registro | CHAVE ESTRANGEIRA (FK) | [PCESTRUTURALAYOUTREGISTRO](../fiscal/PCESTRUTURALAYOUTREGISTRO.md) |

---
*Documentação gerada automaticamente.*
