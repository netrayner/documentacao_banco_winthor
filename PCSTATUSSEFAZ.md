# 📊 Tabela: PCSTATUSSEFAZ

> **Descrição (Oracle):** Mapa de status do serviço da Sefaz

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SIGLAUF | VARCHAR2(5) | Sigla UF da filial | OPERACIONAL | — |
| TIPOSERVICO | VARCHAR2(7) | Tipo do serviço (NFE, NFCE, MDFE, CTE, CCE_NFE, CCE_CTE) | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Tipo do ambiente (homologação = H, produção = P) | OPERACIONAL | — |
| STATUS | VARCHAR2(3) | Status da consulta, 135 = ativo | OPERACIONAL | — |
| DESCRICAOSTATUS | VARCHAR2(120) | Descrição do status | OPERACIONAL | — |
| TEMPORESPOSTAMS | NUMBER(18,8) | Tempo de resposta em milisegundos | OPERACIONAL | — |
| DATAHORAULTCONSULTA | DATE | Data e hora da ultima consulta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
