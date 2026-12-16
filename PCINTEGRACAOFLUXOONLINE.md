# 📊 Tabela: PCINTEGRACAOFLUXOONLINE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Id do registro. | CHAVE PRIMÁRIA (PK) | — |
| ORDEMEXECUCAO | NUMBER(5,0) | Ordem de execução do fluxo online | OPERACIONAL | — |
| IDROTASERVICO | NUMBER(10,0) | Id da rota. | OPERACIONAL | — |
| IDINTEGRACAOCLASSEMETODO | NUMBER(10,0) | Id do recurso. | OPERACIONAL | — |
| IDFLUXO | NUMBER(5,0) | Id do fluxo. | OPERACIONAL | — |
| IDDEPENDENTE | NUMBER(10,0) | Id da rota dependente. | OPERACIONAL | — |
| STATUSEXECUCAO | NUMBER(1,0) | Status da execução do fluxo online. | OPERACIONAL | — |
| IDEMPRESAFILIAL | NUMBER(10,0) | Id da empresa filial a qual o recurso deverá ser executado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
