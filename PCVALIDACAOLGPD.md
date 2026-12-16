# 📊 Tabela: PCVALIDACAOLGPD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODVALIDACAO | NUMBER(8,0) | Identificador único | CHAVE PRIMÁRIA (PK) | — |
| CODTABELA | NUMBER(8,0) | Código que referência a tabela PCTABELALGPD | CHAVE ESTRANGEIRA (FK) | [PCTABELALGPD](PCTABELALGPD.md) |
| DESCRICAO | VARCHAR2(200) | Descrição da validação | OPERACIONAL | — |
| SQL | CLOB | SQL responsável pela validação | OPERACIONAL | — |
| HASH | VARCHAR2(32) | Hash para garantir a fidelidade do dados | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Código da matrícula do usuário que gravou o registro | OPERACIONAL | — |
| DATAHORA | DATE | Data e hora da gravação do registro | OPERACIONAL | — |
| MENSAGEM | CLOB | Mensagem apresentada na validação da anonimização | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
