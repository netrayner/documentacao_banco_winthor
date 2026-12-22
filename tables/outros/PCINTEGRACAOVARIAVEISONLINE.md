# 📊 Tabela: PCINTEGRACAOVARIAVEISONLINE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CHAVE | VARCHAR2(40) | Chave da variável online. | OPERACIONAL | — |
| TIPOCHAVE | VARCHAR2(20) | Tipo da chave da variável online | OPERACIONAL | — |
| TIPOVALOR | VARCHAR2(20) | Tipo do valor da variável online. | OPERACIONAL | — |
| IDFLUXOONLINE | NUMBER(10,0) | Id do registro na tabela pcintegracaofluxoonline | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOFLUXOONLINE](../financeiro/PCINTEGRACAOFLUXOONLINE.md) |
| IDROTASERVICO | NUMBER(10,0) | Id da rota da variável online. | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAOROTASERVICO](../vendas/PCINTEGRACAOROTASERVICO.md) |
| VALOR | CLOB | Valor da variável online. | OPERACIONAL | — |
| ID | NUMBER(10,0) | Id do registro. | CHAVE PRIMÁRIA (PK) | — |
| IDEMPRESAFILIAL | NUMBER(10,0) | Id da empresa filial a qual a variável pertence. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
