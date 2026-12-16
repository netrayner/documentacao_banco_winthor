# 📊 Tabela: PCTABPR_PROGRAMADA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(6,0) | Identificador de registro da tabela. | CHAVE PRIMÁRIA (PK) | — |
| ID_PCPRODUT_PROGRAMADA | NUMBER(6,0) | Identificador de registro da tabela PCPRODUT_PROGRAMADA. | OPERACIONAL | — |
| DATAPROGRAMADA | DATE | Data programada para a configuração da tributação entrar em vigência no produto. | OPERACIONAL | — |
| APLICADA | VARCHAR2(1) | Se a tributação configurada para o produto foi aplicado na data programada (S = SIM; N = NÃO). | OPERACIONAL | — |
| DATAAPLICACAO | DATE | Data e hora da aplicação da configuração tributária no produto. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto que a configuração tributária programada entrará em vigor. | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Número da região que entrará em vigência na precificação do produto. | OPERACIONAL | — |
| CALCULARIPI | VARCHAR2(1) | Se a tributação de IPI será calculada na precificação do produto ao entrar em vigência. | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código da Figura Tributária que entrará em em vigência na precificação do produto. | OPERACIONAL | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da Figura Tributária do PIS/COFINS que entrará em em vigência na precificação do produto. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
