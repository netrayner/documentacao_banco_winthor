# 📊 Tabela: PCOCORBC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBANCO | NUMBER(4,0) | Nº do banco | OPERACIONAL | — |
| CODOCORRENCIA | VARCHAR2(3) | Código | OPERACIONAL | — |
| OCORRENCIA | VARCHAR2(100) | Ocorrência | OPERACIONAL | — |
| BAIXA | VARCHAR2(1) | Baixa | OPERACIONAL | — |
| TARIFA | NUMBER(16,3) | Tarifa | OPERACIONAL | — |
| OCORCARTORIO | VARCHAR2(1) | Cartório | OPERACIONAL | — |
| PROTESTO | VARCHAR2(1) | Indica a ocorrência de protesto. | OPERACIONAL | — |
| TIPOOCORR | NUMBER(3,0) | Indica o tipo da ocorrência magnética. | OPERACIONAL | — |
| CHDESCONTADO | VARCHAR2(1) | Indica a ocorrência para cheque descontado. | OPERACIONAL | — |
| CHDEVOLVIDO | VARCHAR2(1) | Indica a ocorrência para cheque devolvido. | OPERACIONAL | — |
| GERARTARIFA | VARCHAR2(1) | Gerar valores de tarifa? | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do Banco da Ocorrência | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
