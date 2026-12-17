# 📊 Tabela: PCRESTRICAOAVANCADALOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da restrição | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(70) | Descrição resumida da restrição | OPERACIONAL | — |
| DESCRICAODETALHADA | VARCHAR2(300) | Descrição detalhada da restrição | OPERACIONAL | — |
| DATAINICIAL | DATE | Data inicial da vigência da restrição | OPERACIONAL | — |
| DATAFINAL | DATE | Data final da vigência da restrição | OPERACIONAL | — |
| TIPORESTRICAO | VARCHAR2(1) | Tipo de restrição | OPERACIONAL | — |
| LIBERARCOMSENHA | VARCHAR2(1) | Liberação da restrição com senha do usuário. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão da restrição | OPERACIONAL | — |
| CODFUNCEXCLUSAO | NUMBER(8,0) | Código do funcionário que efetuou a exclusão da restrição | OPERACIONAL | — |
| TIPOVALIDACAO | VARCHAR2(1) | Tipo de validação (Capa, Itens e Ambos) | OPERACIONAL | — |
| VIGENCIAINDETERMINADA | VARCHAR2(1) | Define se a vigência será indeterminada | OPERACIONAL | — |
| CODFILTROAVANCADO | NUMBER(10,0) | Código do filtro avançado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
