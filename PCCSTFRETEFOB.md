# 📊 Tabela: PCCSTFRETEFOB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPO | NUMBER(1,0) | 1 - ICMS , 2 - PISCOFINS | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor | OPERACIONAL | — |
| CODCSTPISCOFINSTRANSP | NUMBER(3,0) | Codigo CST PIS/COFINS Transportadora | OPERACIONAL | — |
| CODCSTPISCOFINSPRODUTO | NUMBER(3,0) | Codigo CST PIS/COFINS Tributação de entrada | OPERACIONAL | — |
| CODCSTICMSTRANSP | VARCHAR2(3) | Codigo CST ICMS Transportadora | OPERACIONAL | — |
| CODCSTICMSPRODUTO | VARCHAR2(3) | Codigo CST ICMS Tributação de entrada | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Percentual de PIS | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Percentual de COFINS | OPERACIONAL | — |
| GERABASESEMALIQ | VARCHAR2(1) | Gera Base de PIS/COFINS s/Alíquota | OPERACIONAL | — |
| PERCICMS | NUMBER(12,4) | Percentual de ICMS | OPERACIONAL | — |
| PERCREDICMSCUSTO | NUMBER(12,4) | Percentual de ICMS p/ Calc.Custo | OPERACIONAL | — |
| CFOP | NUMBER(10,0) | CFOP do Conhecimento de Frete | OPERACIONAL | — |
| CONSPEDAGIOICMSFRETEFOB | VARCHAR2(1) | Cons. Pedágio na Base ICMS frete FOB | OPERACIONAL | — |
| CONSPEDAGIOPISCOFINSFRETEFOB | VARCHAR2(1) | Cons. Pedágio na Base PIS/COFINS frete FOB | OPERACIONAL | — |
| PERCICMSRED | NUMBER(18,6) | Percentual de Redução de ICMS | OPERACIONAL | — |
| PAUTA | NUMBER(18,6) | Valor de pauta do ICMS | OPERACIONAL | — |
| PERCREDBASEPISCOFINSFRETE | NUMBER(12,4) | Percentual de redução da base para o calculo pis/cofins Frete | OPERACIONAL | — |
| CODEXCECAOPISCOFINS | NUMBER(6,0) | Código de exceção de PIS/COFINS de tributação por transportadora | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
