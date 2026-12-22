# 📊 Tabela: PCINTEGRACAOGESTAOFLUXO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(19,0) | Id do registro. | CHAVE PRIMÁRIA (PK) | — |
| DATAINICIAL | TIMESTAMP(6) | Data de início da execução do fluxo. | OPERACIONAL | — |
| DATAFINAL | TIMESTAMP(6) | Data de fim da execução do fluxo. | OPERACIONAL | — |
| STATUSEXECUCAO | NUMBER(1,0) | Status da execução do fluxo. | OPERACIONAL | — |
| IDFLUXO | NUMBER(5,0) | Id do fluxo. | OPERACIONAL | — |
| RECURSOFALHA | VARCHAR2(60) | Em caso de falha, descreve o nome do recurso que falhou. | OPERACIONAL | — |
| ERRO | CLOB | Em caso de falha, a descrição do erro. | OPERACIONAL | — |
| CONTADOR | NUMBER(5,0) | Campo para controle das últimas X execuções de cada fluxo. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
