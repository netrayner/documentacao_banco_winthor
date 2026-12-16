# 📊 Tabela: PCPRESTACAOCONTACENTROCUSTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPRESTCONTACENTROCUSTO | NUMBER(10,0) | Código chave primária de Centro Custo | CHAVE PRIMÁRIA (PK) | — |
| CODPRESTACAODETALHE | NUMBER(10,0) | Código chave extrangeira para Item Detalhe | CHAVE ESTRANGEIRA (FK) | [PCPRESTACAOCONTADETALHE](PCPRESTACAOCONTADETALHE.md) |
| CODCENTROCUSTO | VARCHAR2(40) | Código chave extrangeira para Centro Custo | CHAVE ESTRANGEIRA (FK) | [PCCENTROCUSTO](PCCENTROCUSTO.md) |
| PERCENTUAL | NUMBER(10,6) | Valor do percentual do Centro Custo | OPERACIONAL | — |
| STATUSCENTROCUSTO | VARCHAR2(2) | Status do Centro Custo | OPERACIONAL | — |
| MOTIVOAPROVACAO1 | VARCHAR2(50) | Motivo aprovação primeiro aprovador | OPERACIONAL | — |
| MOTIVOAPROVACAO2 | VARCHAR2(50) | Motivo aprovação segundo aprovador | OPERACIONAL | — |
| CODAPROVADORCC1 | NUMBER(8,0) | Código do primeiro aprovador | OPERACIONAL | — |
| CODAPROVADORCC2 | NUMBER(8,0) | Código do segundo aprovador | OPERACIONAL | — |
| STATUSAPROVADORCC1 | VARCHAR2(1) | Status do primeiro aprovador | OPERACIONAL | — |
| STATUSAPROVADORCC2 | VARCHAR2(1) | Status do segundo aprovador | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
