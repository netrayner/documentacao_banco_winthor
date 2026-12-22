# 📊 Tabela: PCREGISTROCIRURGIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCIRURGIA | NUMBER(10,0) | Num. Cirurgia | CHAVE PRIMÁRIA (PK) | — |
| CODMEDICOCIRURGIA | NUMBER(6,0) | Cód. Médico | OPERACIONAL | — |
| CODPACIENTECIRURGIA | NUMBER(9,0) | Cód. Paciente | OPERACIONAL | — |
| DTCIRURGIA | DATE | Data da Cirurgia | OPERACIONAL | — |
| ORDEMCOMPRA | VARCHAR2(20) | Ordem de Compra | OPERACIONAL | — |
| CONVENIO | VARCHAR2(30) | Convênio | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(100) | Observações | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código Promoção | OPERACIONAL | — |
| CODTIPOCIRURGIA | NUMBER(6,0) | Codigo Do Tipo De Cirurgia | OPERACIONAL | — |
| CODCONVENIO | NUMBER(6,0) | Codigo Do Convenio | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
