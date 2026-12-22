# 📊 Tabela: PCBANDEIRASITEF

> **Descrição (Oracle):** Tabela que contém o cadastro de bandeiras do SITEF.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOBANDEIRA | NUMBER(8,0) | Código da bandeira do TEF | CHAVE PRIMÁRIA (PK) | — |
| BANDEIRA | VARCHAR2(50) | Nome da bandeira | OPERACIONAL | — |
| TIPOBANDEIRA | VARCHAR2(25) | Tipo (VOUCHER, CREDITO, DEBITO, etc) | CHAVE PRIMÁRIA (PK) | — |
| SUBTIPOBANDEIRA | VARCHAR2(25) | Subtipo da bandeira | OPERACIONAL | — |
| DETALHES | VARCHAR2(400) | Detalhes de uso e comportamento | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Bandeira ativa ou não | OPERACIONAL | — |
| TIPOTEF | VARCHAR2(50) | Tipo: S - SITEF | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
