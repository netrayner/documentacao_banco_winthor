# 📊 Tabela: PCLAYOUTCOBPOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLAYOUTMAGREG | NUMBER | Codigo layout | CHAVE PRIMÁRIA (PK) | [PCLAYOUTCOBREG](PCLAYOUTCOBREG.md) |
| POSINI | NUMBER | Posição inicial | CHAVE PRIMÁRIA (PK) | — |
| POSFIM | NUMBER | Posição final | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(1000) | Descrição | OPERACIONAL | — |
| FIXO | VARCHAR2(1) | Fixo? | OPERACIONAL | — |
| CONTEUDO | VARCHAR2(200) | Conteudo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
