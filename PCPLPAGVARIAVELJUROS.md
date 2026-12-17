# 📊 Tabela: PCPLPAGVARIAVELJUROS

> **Descrição (Oracle):** Tabela descontos/acréscimos/prazos médios do plano de pagamento variável

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | CHAVE PRIMÁRIA (PK) | — |
| PRAZOMEDIOINICIAL | NUMBER(6,0) | Prazo Médio Inicial | CHAVE PRIMÁRIA (PK) | — |
| PRAZOMEDIOFINAL | NUMBER(6,0) | Prazo Médio Final | CHAVE PRIMÁRIA (PK) | — |
| PERCDESC | NUMBER(18,6) | Percentual de desconto/acréscimo referente ao prazo médio | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
