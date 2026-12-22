# 📊 Tabela: PCCARREGA_PRODUTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| OBJETOREFERENCIA | VARCHAR2(200) | Nome do processo executado | OPERACIONAL | — |
| ULTIMAEXECUCAO_BKP | TIMESTAMP(6) | Sem descrição | OPERACIONAL | — |
| PROCESSANDO | VARCHAR2(1) | Status da execução | OPERACIONAL | — |
| ULTIMAEXECUCAO | TIMESTAMP(6) | Ultima execução do processo na carga | OPERACIONAL | — |
| ULTIMAEXECUCAO_NEW | TIMESTAMP(6) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
