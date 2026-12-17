# 📊 Tabela: PCSERVICOEDIFIL

> **Descrição (Oracle):** Filiais do Serviço de EDI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSERVICOEDI | NUMBER(6,0) | Código do Serviço de EDI | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| CXPOSTALREMET | VARCHAR2(35) | Caixa Postal do Remetente | OPERACIONAL | — |
| CODFILIALVAN | VARCHAR2(20) | Código da Filial na VAN | OPERACIONAL | — |
| DIRETORIO | VARCHAR2(200) | Diretório | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
