# 📊 Tabela: PCDICIONARIOCONFIGURACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDICIONARIOCONFIGURACAO | NUMBER(22,0) | Chave do dicionario de configuração | CHAVE PRIMÁRIA (PK) | — |
| TIPODICIONARIOCONFIGURACAO | VARCHAR2(50) | String que representa o dado de dicionario de configuração de forma mais resumida e programatica | OPERACIONAL | — |
| TEMPLATEDICIONARIO | VARCHAR2(4000) | String que contem dados necessários para construção da tela de configuração | OPERACIONAL | — |
| CODTIPOCONFIGURACAO | NUMBER(5,0) | FK que liga a tabela PCTIPOCONFIGURACAO | CHAVE ESTRANGEIRA (FK) | [PCTIPOCONFIGURACAO](PCTIPOCONFIGURACAO.md) |

---
*Documentação gerada automaticamente.*
