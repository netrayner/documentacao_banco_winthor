# 📊 Tabela: PCCOTACAOSESI

> **Descrição (Oracle):** Tabela de cotações para integração SESI (

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOTACAO | NUMBER(10,0) | Código da cotação. | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do cliente. | OPERACIONAL | — |
| DTINIVALIDADE | DATE | Data de inicio da validade. | OPERACIONAL | — |
| DTFIMVALIDADE | DATE | Data final de validade. | OPERACIONAL | — |
| DTRESPOSTA | DATE | Data de resposta da cotação. | OPERACIONAL | — |
| DTLIMITE | DATE | Indica a data limite da cotação. | OPERACIONAL | — |
| HORALIMITE | NUMBER(2,0) | Hora máxima que o arquivo pode ser exportado. | OPERACIONAL | — |
| MINUTOLIMITE | NUMBER(2,0) | Minuto máximo que o arquivo pode ser exportado. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | A data em que a cotação foi excluida do winthor. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
