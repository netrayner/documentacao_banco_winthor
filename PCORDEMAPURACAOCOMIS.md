# 📊 Tabela: PCORDEMAPURACAOCOMIS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Campo para armazenar o código da filial. | CHAVE PRIMÁRIA (PK) | — |
| CODCOMIS | NUMBER(2,0) | Campo para armazenar o código do tipo de comissão. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Campo para armazenar a descrição do tipo de comissão. | OPERACIONAL | — |
| ORDEM | NUMBER(2,0) | Campo para armazenar a ordem de apuração para cada tipo de comissão. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
