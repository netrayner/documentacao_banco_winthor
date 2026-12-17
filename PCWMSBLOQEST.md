# 📊 Tabela: PCWMSBLOQEST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODENDERECO | NUMBER(10,0) | Código do endereço bloqueado | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | código do produto no endereço | OPERACIONAL | — |
| TIPO | VARCHAR2(2) | Tipo do bloqueio, 'BC' , bloqueio comercial e BL , bloqueio logistico | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade bloqueada | OPERACIONAL | — |
| DTVAL | DATE | Data de validade do produto bloqueado no endereço | OPERACIONAL | — |
| NUMBONUS | NUMBER(10,0) | Numero do bônus. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
