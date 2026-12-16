# 📊 Tabela: PCHISTSERASA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data de registro | OPERACIONAL | — |
| USUARIO | VARCHAR2(100) | Usuário | OPERACIONAL | — |
| MAQUINA | VARCHAR2(100) | Máquina do usuário | OPERACIONAL | — |
| ROTINA | VARCHAR2(100) | Rotina que inseriu registro | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de venda | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Prestação | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do Cliente | OPERACIONAL | — |
| TIPO | VARCHAR2(20) | Inclusão / Alteração / Exclusão | OPERACIONAL | — |
| DTENVIOSERASA | DATE | Data de envio ao Serasa | OPERACIONAL | — |
| DTENVIOSERASAANT | DATE | Data de envio ao Serasa Anterior | OPERACIONAL | — |
| DTRETIRADASERASA | DATE | Data de exclusão do Serasa | OPERACIONAL | — |
| DTRETIRADASERASAANT | DATE | Data de exclusão do Serasa Anterior | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
