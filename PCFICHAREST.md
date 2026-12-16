# 📊 Tabela: PCFICHAREST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código Filial | OPERACIONAL | — |
| NUMFICHA | NUMBER(10,0) | Número da ficha | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data inclusão | OPERACIONAL | — |
| DTULTVENDA | DATE | Data da última venda com a ficha | OPERACIONAL | — |
| CODFUNCINC | NUMBER(8,0) | Código do funcionário que incluiu a ficha | OPERACIONAL | — |
| CODFUNCULTVENDA | NUMBER(8,0) | Código do funcionário que realizou a última venda com a ficha | OPERACIONAL | — |
| DTINATIV | DATE | Data da inativação | OPERACIONAL | — |
| OBS | VARCHAR2(80) | Observação | OPERACIONAL | — |
| CODFUNCINATIV | NUMBER(8,0) | Código do funcionário que desativou a ficha | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo Ficha ou Tipo Mesa | OPERACIONAL | — |
| CODINTERNO | NUMBER(10,0) | Código interno da ficha dentro da Catraca | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
