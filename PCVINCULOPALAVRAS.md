# 📊 Tabela: PCVINCULOPALAVRAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPOVINCULO | VARCHAR2(20) | TIPO DO VINCULO QUE FOI REALIZADO | CHAVE PRIMÁRIA (PK) | — |
| CODIGOVINCULO | NUMBER(20,0) | CODIGO QUE FOI CADASTRADO NO VINCULO DE ACORDO COM O TIPO | CHAVE PRIMÁRIA (PK) | — |
| CODIGOPALAVRACHAVE | NUMBER(20,0) | CODIGO DO KEY WORD QUE FOI VINCULADO | CHAVE PRIMÁRIA (PK) | — |
| DTEXCLUSAO | DATE | Data de exclusão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
