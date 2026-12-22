# 📊 Tabela: PCRESTRICAOAVANCADA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da Restrição Avançada | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(70) | Descrição Resumida | OPERACIONAL | — |
| DESCRICAODETALHADA | VARCHAR2(300) | Descrição Detalhada | OPERACIONAL | — |
| DATAINICIAL | DATE | Data Inicial | OPERACIONAL | — |
| DATAFINAL | DATE | Data Final | OPERACIONAL | — |
| TIPORESTRICAO | VARCHAR2(1) | Tipo de Restrição (Exclusividade, Proibição) | OPERACIONAL | — |
| LIBERARCOMSENHA | VARCHAR2(1) | Liberar com Senha | OPERACIONAL | — |
| TIPOVALIDACAO | VARCHAR2(1) | Tipo de validação (Capa, Itens e Ambos) | OPERACIONAL | — |
| VIGENCIAINDETERMINADA | VARCHAR2(1) | Define se a vigência será indeterminada | OPERACIONAL | — |
| CODFILTROAVANCADO | NUMBER(10,0) | Código do filtro avançado | CHAVE ESTRANGEIRA (FK) | [PCFILTROAVANCADO](../outros/PCFILTROAVANCADO.md) |

---
*Documentação gerada automaticamente.*
