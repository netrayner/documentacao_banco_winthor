# 📊 Tabela: PCTABCOMISS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFAIXA | NUMBER(4,0) | Código da faixa | CHAVE PRIMÁRIA (PK) | — |
| PERCDESCINI | NUMBER(10,6) | Desconto progressivo inicial | OPERACIONAL | — |
| PERCDESCFIM | NUMBER(10,6) | Desconto progressivo final | OPERACIONAL | — |
| PERCOMINT | NUMBER(8,4) | Comissão interna | OPERACIONAL | — |
| PERCOMEXT | NUMBER(8,4) | Comissão externa | OPERACIONAL | — |
| PERCOMREP | NUMBER(8,4) | Comissão do representante | OPERACIONAL | — |
| TIPOAPLICCOMISS | VARCHAR2(1) | Aplicação da comissão | OPERACIONAL | — |
| INDICE | NUMBER(18,6) | Índice | OPERACIONAL | — |
| LETRACOMISS | VARCHAR2(2) | Letra comissão | OPERACIONAL | — |
| DTINICIO | DATE | Data inicial | OPERACIONAL | — |
| DTFIM | DATE | Data final | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
