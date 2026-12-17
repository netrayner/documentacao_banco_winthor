# 📊 Tabela: PCDOCELETRONICO

> **Descrição (Oracle):** Tabela armazena XML NFe / CTe.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Número Transação. | CHAVE PRIMÁRIA (PK) | — |
| MOVIMENTO | VARCHAR2(1) | Tipo de NF(S - Saída,E - Entrada). | CHAVE PRIMÁRIA (PK) | — |
| XMLNFE | CLOB | Arquivo XML da NFe. | OPERACIONAL | — |
| XMLCTE | CLOB | Arquivo XML da CTe. | OPERACIONAL | — |
| XMLCCE | CLOB | Arquivo XML do Cce. | OPERACIONAL | — |
| XMLMDFE | CLOB | Arquivo XML do MDFe. | OPERACIONAL | — |
| XMLNFECANC | VARCHAR2(4000) | NC\tXML DE CANCELAMENTO. | OPERACIONAL | — |
| XMLNFEINUT | VARCHAR2(4000) | INC\tXML DE INUTILIZACAO. | OPERACIONAL | — |
| XMLCTECANC | VARCHAR2(4000) | XML DE CANCELAMENTO DOS CTEs | OPERACIONAL | — |
| XMLNFCE | CLOB | XML venda NFCE | OPERACIONAL | — |
| XMLNFECANCELAMENTO | CLOB | Sem descrição | OPERACIONAL | — |
| XMLCTECANCELAMENTO | CLOB | Sem descrição | OPERACIONAL | — |
| XMLCTEDESACORDO | CLOB | XML do do evento de prestação de desacordo do Cte | OPERACIONAL | — |
| XMLNFCECANCELAMENTO | CLOB | XML De cancelamento NFCE | OPERACIONAL | — |
| XMLASSINADO | CLOB | Arquivo XML Assinado de NF-e, CT-e, MDF-e | OPERACIONAL | — |
| XMLCTECOMPROVANTEENTREGA | CLOB | XML do evento de comprovante de entrega do CT-e | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| XMLINSUCESSOENTREGA | CLOB | Contém o XML do Evento de Insucesso de Entrega CTE | OPERACIONAL | — |
| XMLCANCINSUCESSOENTREGA | CLOB | Guardar xml do evento de cancelamento de insucesso na entrega | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
