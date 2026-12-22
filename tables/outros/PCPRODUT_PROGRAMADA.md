# 📊 Tabela: PCPRODUT_PROGRAMADA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(6,0) | \tIdentificador de registro da tabela. | CHAVE PRIMÁRIA (PK) | — |
| DATAPROGRAMADA | DATE | Data programada para a configuração da tributação entrar em vigência no produto. | OPERACIONAL | — |
| APLICADA | VARCHAR2(1) | Se a tributação configurada para o produto foi aplicado na data programada (S = SIM; N = NÃO). | OPERACIONAL | — |
| DATAAPLICACAO | DATE | Data e hora da aplicação da configuração tributária no produto. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto que a configuração tributária programada entrará em vigor. | OPERACIONAL | — |
| NBM | VARCHAR2(15) | Código NCM que entrará em vigência no produto. | OPERACIONAL | — |
| EXTIPI | VARCHAR2(3) | Extensão do IPI que entrará em vigência no produto. | OPERACIONAL | — |
| CODNCMEX | VARCHAR2(20) | Código NCM com extensão que entrará em vigência no produto. | OPERACIONAL | — |
| PERCIPIVENDA | NUMBER(10,2) | Percentual do IPI de Venda que entrará em vigência no produto. | OPERACIONAL | — |
| VLPAUTAIPIVENDA | NUMBER(10,2) | Valor da Pauta do IPI de Venda que entrará em vigência no produto. | OPERACIONAL | — |
| VLIPIPORKGVENDA | NUMBER(10,2) | Valor do IPI por Quilo (KG) de Venda que entrará em vigência no produto. | OPERACIONAL | — |
| VLIPIPAUTATV10 | NUMBER(10,2) | Valor de Pauta do IPI na Venda TV10 que entrará em vigência no produto. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
