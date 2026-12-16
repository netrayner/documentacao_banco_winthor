# 📊 Tabela: PCAGENDADORMALHA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAGENDADORMALHA | NUMBER(10,0) | Identificador da tabela | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(250) | Descrição da malha | OPERACIONAL | — |
| DATAVIGENCIAINICIAL | TIMESTAMP(6) | Data de inicio para execução da malha | OPERACIONAL | — |
| DATAVIGENCIAFINAL | TIMESTAMP(6) | Data limite para execução da malha | OPERACIONAL | — |
| CRIADOSISTEMA | VARCHAR2(1) | Malha criada pelo sistema. | OPERACIONAL | — |
| LIMITEPERIODO | VARCHAR2(1) | Limite de período | OPERACIONAL | — |
| TIPOEXECUCAO | VARCHAR2(1) | Tipo da execução | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
