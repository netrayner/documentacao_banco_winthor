# 📊 Tabela: PCHISTMOVINSERVIVEL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODHISTMOVINSERVIVEL | NUMBER(6,0) | Código identificador sequencial para historico de movimentação de inservível | CHAVE PRIMÁRIA (PK) | — |
| CODMOVINSERVIVEL | NUMBER(6,0) | Código da movimentação que este registro de log se refere | OPERACIONAL | — |
| DTREGISTRO | DATE | Data de registro do histórico | OPERACIONAL | — |
| ROTINA | VARCHAR2(50) | Nome da rotina que foi executado a operação | OPERACIONAL | — |
| USUARIO | VARCHAR2(30) | Nome do usuário que realizou a operação | OPERACIONAL | — |
| EQUIPAMENTO | VARCHAR2(70) | Nome do equipamento de onde foi realizado a operação | OPERACIONAL | — |
| SALDOKG | NUMBER(12,6) | Novo saldo de Carcaça em (KG) | OPERACIONAL | — |
| SALDOKGANT | NUMBER(12,6) | Saldo anterior de Carcaça em (KG) | OPERACIONAL | — |
| SALDOVL | NUMBER(18,6) | Novo saldo de Carcaça em Valor R$ | OPERACIONAL | — |
| SALDOVLANT | NUMBER(18,6) | Saldo anterior de Carcaça em Valor R$ | OPERACIONAL | — |
| HISTORICO | VARCHAR2(1000) | Historico do que foi realizado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
