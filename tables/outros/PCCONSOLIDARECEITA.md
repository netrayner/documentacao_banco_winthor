# 📊 Tabela: PCCONSOLIDARECEITA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMREGISTRO | NUMBER(10,0) | Número do registro | CHAVE PRIMÁRIA (PK) | — |
| CLASSIFICACAOCENTRORECEITA | VARCHAR2(1) | Tipo do Centro de Receita, parametrizado na rotina 132 | OPERACIONAL | — |
| CODIGO | NUMBER(6,0) | Irá grava o código do Centro de receita conforme parametrização da rotina 132 (Fornecedor, Departamento, Seção, Categoria, Supervisor e RCA) | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de Venda | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de Venda | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota fiscal | OPERACIONAL | — |
| VLTOTALNOTA | NUMBER(22,6) | Valor total da nota | OPERACIONAL | — |
| VLICMS | NUMBER(22,6) | Valor do ICMS | OPERACIONAL | — |
| VLPIS | NUMBER(22,6) | Valor de PIS | OPERACIONAL | — |
| VLCOFINS | NUMBER(22,6) | Valor de COFINS | OPERACIONAL | — |
| VLISENTAS | NUMBER(22,6) | Valor Isentas | OPERACIONAL | — |
| VLOUTRAS | NUMBER(22,6) | Valor Outras | OPERACIONAL | — |
| VLFRETE | NUMBER(22,6) | Valor Frete | OPERACIONAL | — |
| VLST | NUMBER(22,6) | Valor ST | OPERACIONAL | — |
| VLIPI | NUMBER(22,6) | Valor IPI | OPERACIONAL | — |
| VLIMPOSTOESTADUAL | NUMBER(22,6) | Valor Imposto Estadual | OPERACIONAL | — |
| VLREPASSE | NUMBER(22,6) | Valor Repasse | OPERACIONAL | — |
| VLSUBSTRETENCAO | NUMBER(22,6) | Valor Substituição Retenção | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(22,6) | Valor Credito Presumido | OPERACIONAL | — |
| VLISENTASDAPI | NUMBER(22,6) | Valor Isentas DAPI | OPERACIONAL | — |
| VLNAOTRIBUTADODAPI | NUMBER(22,6) | Valor não Tributado DAPI | OPERACIONAL | — |
| VLBASERETENCAODAPI | NUMBER(22,6) | Valor Base Retenção DAPI | OPERACIONAL | — |
| VLSUSPENSASDAPI | NUMBER(22,6) | Valor Suspensas DAPI | OPERACIONAL | — |
| VLSTDAPI | NUMBER(22,6) | Valor ST DAPI | OPERACIONAL | — |
| VLOUTRASDAPI | NUMBER(22,6) | Valor outras DAPI | OPERACIONAL | — |
| VLISENTASIPI | NUMBER(22,6) | Valos Isentas IPI | OPERACIONAL | — |
| VLOUTRASIPI | NUMBER(22,6) | Valor outras IPI | OPERACIONAL | — |
| VLFUNCEP | NUMBER(22,6) | Valor Fundo de Combate a Pobreza | OPERACIONAL | — |
| VLICMSDIFERENCIALALIQ | NUMBER(22,6) | Valor ICMS Diferencial Alíquota | OPERACIONAL | — |
| VLICMSUFDESTINO | NUMBER(22,6) | Valor ICMS UF Destino | OPERACIONAL | — |
| VLICMSUFREMETENTE | NUMBER(22,6) | Valor ICMS UF Remetente | OPERACIONAL | — |
| VLOUTRASDESPESAS | NUMBER(22,6) | Valor Outras Despesas | OPERACIONAL | — |
| VLFECP | NUMBER(22,6) | Valor FECP | OPERACIONAL | — |
| VLACRESCIMOFUNCEP | NUMBER(22,6) | Valor Acréscimo Funcep | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código fiscal | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação tributária | OPERACIONAL | — |
| PERCICM | NUMBER(8,4) | Alíquota de ICMS | OPERACIONAL | — |
| DTMOV | DATE | Data da movimentação, antes de abril de 2023 era usada a data de movimentação da PCMOV e agora é usado a data de entrada e data de saída da PCNFENT e PCNFSAID respectivamente. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| QUANTIDADE | NUMBER(22,6) | Quantidade movimentada | OPERACIONAL | — |
| VLUNITARIO | NUMBER(22,6) | Valor unitário da movimentação | OPERACIONAL | — |
| PERCFUNCEP | NUMBER(18,6) | Alíquota de FUNCEP | OPERACIONAL | — |
| VLSTBCR | NUMBER(22,6) | Valor ST BCR | OPERACIONAL | — |
| VLSTFORANF | NUMBER(22,6) | Valor ST Fora da nota fiscal | OPERACIONAL | — |
| VLICMSBCR | NUMBER(22,6) | Valor do ICMS BCR. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
