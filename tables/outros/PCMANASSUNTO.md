# 📊 Tabela: PCMANASSUNTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODASSUNTO | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| ASSUNTO | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CODSETOR | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PRAZO1 | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PRAZO2 | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PRAZO3 | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODFUNC1 | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNC2 | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNC3 | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNC4 | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PRAZO4 | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| COPIA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PRAZOSETOR | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODOPERCOMUNICACAO | NUMBER(8,0) | Indica o operador comunicação. | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Indica se o registro esta ativo/inativo. | OPERACIONAL | — |
| GERAAGENDA | VARCHAR2(1) | Gera Agenda automaticamente ao gerar uma manifestação. | OPERACIONAL | — |
| INTERNO | VARCHAR2(1) | Manifestação Interna. | OPERACIONAL | — |
| OBRIGAQTDE | VARCHAR2(1) | Obriga Quantidade | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
