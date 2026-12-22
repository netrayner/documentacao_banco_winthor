# 📊 Tabela: PCAUTORCLIENTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código cliente PC | CHAVE PRIMÁRIA (PK) | — |
| DEVEVALIDAR | VARCHAR2(1) | Flag para verificar se assina o registro | OPERACIONAL | — |
| HASH | VARCHAR2(100) | Hash das informações | OPERACIONAL | — |
| DATAATUALIZACAO | DATE | Data da atualização do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
