# 📊 Tabela: PCINTEGRACAOGESTAODETALHES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAFINAL | DATE | Data final da execução do detalhe. | OPERACIONAL | — |
| ID | NUMBER(30,0) | Id da tabela. | CHAVE PRIMÁRIA (PK) | — |
| IDGESTAORECURSO | NUMBER(25,0) | Chave estrangeira para a tabela PCINTEGRACAOGESTAORECURSO. | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOGESTAORECURSO](PCINTEGRACAOGESTAORECURSO.md) |
| DATAINICIAL | DATE | Data inicial da execução do detalhe. | OPERACIONAL | — |
| STATUSEXECUCAO | NUMBER(1,0) | Status da execução do detalhe. | OPERACIONAL | — |
| NOMETHREAD | VARCHAR2(60) | Nome da thread que está executando o detalhe; | OPERACIONAL | — |
| DESCRICAO | CLOB | Descrição do detalhe; | OPERACIONAL | — |
| ERRO | CLOB | Descrição em caso de falha na execução do detalhe; | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
