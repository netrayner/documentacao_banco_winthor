# 📊 Tabela: PCCONTRATOCOMODLOC

> **Descrição (Oracle):** Tabela de contratos de comodato e locação.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCONTRATO | NUMBER(8,0) | Indica o número do contrato. | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Indica a data de cadastro do contrato. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Indica o código do cliente. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| DTVIGENCIAINI | DATE | Indica a data inicial de vigência. | OPERACIONAL | — |
| DTVIGENCIAFIN | DATE | Indica a data final de vigência. | OPERACIONAL | — |
| TIPO | NUMBER(3,0) | Indica o tipo do contrato. | OPERACIONAL | — |
| OBS | VARCHAR2(300) | Infica a observação do contrato. | OPERACIONAL | — |
| DTVIGENCIAFINORIG | DATE | Indica a data final de vigência original. | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status do Contrato de Comodato. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do RCA do Contrato | OPERACIONAL | — |
| CODRCA | NUMBER(8,0) | Código do RCA do Contrato | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
