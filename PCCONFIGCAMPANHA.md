# 📊 Tabela: PCCONFIGCAMPANHA

> **Descrição (Oracle):** Tabela de configuração de campanha

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(4,0) | Código da configuração de campanha. | CHAVE PRIMÁRIA (PK) | — |
| TIPOMETA | VARCHAR2(2) | Tipo de meta. | CHAVE PRIMÁRIA (PK) | — |
| COLUNA | VARCHAR2(32) | Coluna do critério. | CHAVE PRIMÁRIA (PK) | — |
| OBRIGATORIO | VARCHAR2(2) | Indica se o critério e obrigatório ou não na apuração | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
