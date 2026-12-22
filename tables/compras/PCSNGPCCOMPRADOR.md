# 📊 Tabela: PCSNGPCCOMPRADOR

> **Descrição (Oracle):** Compradores no SNGPC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CPFCOMPR | VARCHAR2(14) | CPF do Comprador | CHAVE PRIMÁRIA (PK) | — |
| NOMECOMPR | VARCHAR2(100) | Nome Comprador | OPERACIONAL | — |
| CODTIPODOCUM | NUMBER(2,0) | Código do Tipo de Documento do Comprador | OPERACIONAL | — |
| TIPOORGAOEXP | VARCHAR2(8) | Orgão Expedidor do Documento do Comprador | OPERACIONAL | — |
| NUMDOCUM | VARCHAR2(30) | Número do Documento do Comprador | OPERACIONAL | — |
| UFDOCUM | VARCHAR2(2) | UF Emissão do Documento do Comprador | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
