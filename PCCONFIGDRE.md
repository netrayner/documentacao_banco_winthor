# 📊 Tabela: PCCONFIGDRE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONFIG | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| ORDEM | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| DESC_OPERACAO | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| REGRA | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| CODCONFIGPAI | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| TIPORESULTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VALORMANUAL | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| DESC_RESULTADO | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| CODCONTAREDUZIDO | VARCHAR2(12) | Código da conta reduzido | OPERACIONAL | — |
| CODDEMONST | NUMBER(6,0) | . Faz relacionamento com o demonstrativo a qual as regras pertencem. | OPERACIONAL | — |
| BASEVERTICAL | VARCHAR2(1) | Indica o grupo para análise vertical. | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Indica o código do plano de contas. | OPERACIONAL | — |
| NATUREZALANC | VARCHAR2(1) | Considera ST NF no Custo Contábil. | OPERACIONAL | — |
| SALDODFC | NUMBER(1,0) | Considera ST Guia no Custo Contábil. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
