# 📊 Tabela: PCCAPAVINCULOENTPRODESTOQUE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSEQVINCULO | NUMBER(18,0) | Sequência de cadastro | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial da Operação | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| DTINVENTARIO | DATE | Data do inventário | OPERACIONAL | — |
| QTEST | NUMBER(22,8) | Quantidade de produtos em estoque com base na informação da pchistest | OPERACIONAL | — |
| QTTRANSITOTV13 | NUMBER(22,8) | Quantidade de produtos em transito TV13 | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Código da Situação Tributária | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Unidade | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(20) | Código Interno do produto | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Descrição do produto | OPERACIONAL | — |
| NCM | VARCHAR2(15) | Código do NCM | OPERACIONAL | — |
| VLTOTALBASEICMS | NUMBER(18,6) | Soma da base de cálculo de icms normal das notas | OPERACIONAL | — |
| VLTOTALICMS | NUMBER(18,6) | Soma do icms normal das notas | OPERACIONAL | — |
| VLTOTALBASEST | NUMBER(18,6) | Soma da base de cálculo de icms ST | OPERACIONAL | — |
| VLTOTALST | NUMBER(18,6) | Soma do icms ST | OPERACIONAL | — |
| VLTOTALBASEICMSBCR | NUMBER(18,6) | Soma da base de cálculo de icms BCR | OPERACIONAL | — |
| VLTOTALICMSBCR | NUMBER(18,6) | Soma so icms BCR | OPERACIONAL | — |
| VLTOTALBASESTFORANF | NUMBER(18,6) | Soma da Base de cálculo do ST fora da Nota | OPERACIONAL | — |
| VLTOTALSTFORANF | NUMBER(18,6) | Soma do ST fora da Nota | OPERACIONAL | — |
| VLTOTALBASESTBCR | NUMBER(18,6) | Soma da Base do ST BCR | OPERACIONAL | — |
| VLTOTALSTSTBCR | NUMBER(18,6) | Soma do ST BCR | OPERACIONAL | — |
| VLMEDIABASEICMS | NUMBER(18,6) | Valor médio da Base de icms | OPERACIONAL | — |
| VLMEDIAICMS | NUMBER(18,6) | Valor médio do icms | OPERACIONAL | — |
| VLMEDIABASEST | NUMBER(18,6) | Valor médio da Base ST | OPERACIONAL | — |
| VLMEDIAST | NUMBER(18,6) | Valor médio da ST | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(18,6) | Custo Contábio do Dia | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(18,6) | Custo Financeiro do dia | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(18,6) | Custo Real do dia | OPERACIONAL | — |
| VLCUSTOREALSEMST | NUMBER(18,6) | Custo Real sem ST do dia | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(18,6) | Custo Rep do dia | OPERACIONAL | — |
| VLCUSTOULTENT | NUMBER(18,6) | Custo última entrada do dia | OPERACIONAL | — |
| VLULTENT | NUMBER(18,6) | Valor última entrada | OPERACIONAL | — |
| VLULTENTCONTSEMST | NUMBER(18,6) | Valor última entrada sem ST | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(20,6) | Valor da base de cálculo do Pis/Cofins | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do Pis | OPERACIONAL | — |
| VLCOFINS | NUMBER(24,6) | Valor do Cofins | OPERACIONAL | — |
| VLBASEIPI | NUMBER(18,6) | Valor da base de cálculo do IPI | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor do IPI | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor do FECP | OPERACIONAL | — |
| VLFECPSTGUIA | NUMBER(18,6) | Valor do FECP de ST Guia | OPERACIONAL | — |
| VLFCPSTRET | NUMBER(18,6) | Valor do FECP ST Retido | OPERACIONAL | — |
| VLMEDIAFCP | NUMBER(18,6) | Valor média do FCP | OPERACIONAL | — |
| VLTOTALICMSRESTITUIR | NUMBER(18,6) | Total ICMS a restituir (Base ST pela Alíquota interna do cadastro de produto por filial) | OPERACIONAL | — |
| VLMEDIAPUNIT | NUMBER(18,6) | Valor médio do punit | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
