# 📊 Tabela: PCMONITORAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQUENCIA | NUMBER(12,0) | Sequence da tabela | CHAVE PRIMÁRIA (PK) | — |
| ROTINA | VARCHAR2(200) | Codigo da Rotina de origem | OPERACIONAL | — |
| EQUIPAMENTO | VARCHAR2(200) | Nome da Maquina de origem | OPERACIONAL | — |
| USUARIO | VARCHAR2(100) | Usuário de Origem | OPERACIONAL | — |
| DATA | DATE | Data do registro | OPERACIONAL | — |
| HORA | VARCHAR2(10) | Hora do Registro | OPERACIONAL | — |
| FONTE | VARCHAR2(2000) | Fonte de Origem | OPERACIONAL | — |
| LOG | VARCHAR2(4000) | Log registrado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
