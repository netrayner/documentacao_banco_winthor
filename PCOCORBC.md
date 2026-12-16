# 📊 Tabela: PCOCORBC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBANCO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODOCORRENCIA | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| OCORRENCIA | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| BAIXA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TARIFA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| OCORCARTORIO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PROTESTO | VARCHAR2(1) | Indica a ocorrência de protesto. | OPERACIONAL | — |
| TIPOOCORR | NUMBER(3,0) | Indica o tipo da ocorrência magnética. | OPERACIONAL | — |
| CHDESCONTADO | VARCHAR2(1) | Indica a ocorrência para cheque descontado. | OPERACIONAL | — |
| CHDEVOLVIDO | VARCHAR2(1) | Indica a ocorrência para cheque devolvido. | OPERACIONAL | — |
| GERARTARIFA | VARCHAR2(1) | Gerar valores de tarifa? | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do Banco da Ocorrência | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
