# 📊 Tabela: PCINTEGRACAOGESTAOTEMPO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(30,0) | Id da tabela | CHAVE PRIMÁRIA (PK) | — |
| IDGESTAORECURSO | NUMBER(25,0) | Chave estrangeira para a tabela PCINTEGRACAOGESTAORECURSO | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOGESTAORECURSO](PCINTEGRACAOGESTAORECURSO.md) |
| TEMPODECORRIDO | NUMBER(10,0) | Tempo em milissegundos de determinado processamento | OPERACIONAL | — |
| DESCRICAO | CLOB | Descrição do processamento | OPERACIONAL | — |
| NOMETHREAD | VARCHAR2(60) | Nome da thread que está executando o processamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
