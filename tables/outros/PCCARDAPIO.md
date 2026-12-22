# 📊 Tabela: PCCARDAPIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCARDAPIO | NUMBER(6,0) | Codigo Cardapio | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(60) | Descição do Cardapio | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo Filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| ATIVO | VARCHAR2(1) | Ativo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
