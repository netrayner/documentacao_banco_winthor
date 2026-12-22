# 📊 Tabela: PCEMAILUSUARIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO_USUARIO | NUMBER(10,0) | CODIGO_USUARIO | CHAVE PRIMÁRIA (PK) | — |
| CODIGO_ROTINA | NUMBER(10,0) | CODIGO_ROTINA | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(35) | NOME | OPERACIONAL | — |
| EMAIL | VARCHAR2(256) | EMAIL | OPERACIONAL | — |
| SENHA | VARCHAR2(35) | SENHA | OPERACIONAL | — |
| CODIGO_SERVIDOR | NUMBER(10,0) | CODIGO_SERVIDOR | CHAVE ESTRANGEIRA (FK) | [PCINFORMACAOSERVIDOR](PCINFORMACAOSERVIDOR.md) |

---
*Documentação gerada automaticamente.*
