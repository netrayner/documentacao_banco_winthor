# 📊 Tabela: PCINTEGRACAOGESTAORECURSO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(25,0) | Id da tabela. | CHAVE PRIMÁRIA (PK) | — |
| DATAINICIAL | DATE | Data inicial da execução do recurso. | OPERACIONAL | — |
| IDGESTAOFLUXO | NUMBER(19,0) | Chave estrangeira para a tabela PCINTEGRACAOGESTAOFLUXO. | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOGESTAOFLUXO](PCINTEGRACAOGESTAOFLUXO.md) |
| DATAFINAL | DATE | Data final da execução do recurso. | OPERACIONAL | — |
| STATUSEXECUCAO | NUMBER(1,0) | Status da execução do recurso. | OPERACIONAL | — |
| IDROTASERVICO | NUMBER(10,0) | Id da rota referente ao recurso. | OPERACIONAL | — |
| NOMERECURSO | VARCHAR2(100) | Nome do recurso que está sendo executado. | OPERACIONAL | — |
| QUANTIDADEBUSCA | NUMBER(10,0) | Quantidade buscada nos plugins de busca | OPERACIONAL | — |
| QUANTIDADEENVIO | NUMBER(10,0) | Quantidade de envio nos plugins de envio | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
