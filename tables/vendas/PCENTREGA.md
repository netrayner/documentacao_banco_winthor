# 📊 Tabela: PCENTREGA

> **Descrição (Oracle):** Tabela de Endereços de Entrega.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODENDENT | NUMBER(6,0) | Código Endereço de Entrega. | CHAVE PRIMÁRIA (PK) | — |
| CODPRACA | NUMBER(4,0) | Código praça. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código cliente. | OPERACIONAL | — |
| LOCALENTREGA | VARCHAR2(60) | Local entrega. | OPERACIONAL | — |
| ENDENTREGA | VARCHAR2(60) | Endereço entrega. | OPERACIONAL | — |
| BAIRROENTREGA | VARCHAR2(40) | Bairro entrega. | OPERACIONAL | — |
| MUNIENTREGA | VARCHAR2(20) | Cidade entrega. | OPERACIONAL | — |
| ESTENTREGA | VARCHAR2(2) | Estado entrega. | OPERACIONAL | — |
| NUMEROENTREGA | VARCHAR2(6) | Número da Entrega | OPERACIONAL | — |
| COMPLEMENTOENTREGA | VARCHAR2(80) | Complemento Entrega | OPERACIONAL | — |
| CEPENTREGA | VARCHAR2(9) | CEP do Endereço de Entrega | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
