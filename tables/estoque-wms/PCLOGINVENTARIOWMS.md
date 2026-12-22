# 📊 Tabela: PCLOGINVENTARIOWMS

> **Descrição (Oracle):** Tabela usada para gravar os dados antes e depois da atualização do inventário no WMS.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| CODPARAMINVENT | NUMBER(10,0) | Código do parâmetro usado na montagem do inventário.. | OPERACIONAL | — |
| NUMINVENT | NUMBER(10,0) | Número do inventário. | OPERACIONAL | — |
| CODENDERECO | NUMBER(10,0) | Código do endereço. | OPERACIONAL | — |
| QTANT | NUMBER(20,8) | Quantidade anterior. | OPERACIONAL | — |
| QTINVENT | NUMBER(20,8) | Quantidade inventariada. | OPERACIONAL | — |
| DTVALANT | DATE | Data de validade anterior. | OPERACIONAL | — |
| DTVALINVENT | DATE | Data de validade inventariada. | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Indica o código do produto do inventário. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Indica o número do lote de inventário. | OPERACIONAL | — |
| VERSAO | NVARCHAR2(28) | IVERSAO DA ROTINA | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | CODIGO DA ROTINA | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
