# 📊 Tabela: PCGMMETAGLOBALTEMP

> **Descrição (Oracle):** Tabela Temporária de Apuração da Meta

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda | OPERACIONAL | — |
| CODCOMBINACAO | NUMBER(10,0) | Código da combinação da meta | OPERACIONAL | — |
| CODENTIDADE | VARCHAR2(100) | Código da entidade da meta | OPERACIONAL | — |
| CODMETA | NUMBER(10,0) | Código da meta | OPERACIONAL | — |
| CODTIPOMETA | NUMBER(10,0) | Código do tipo de meta | OPERACIONAL | — |
| CODINDICADOR | NUMBER(10,0) | Código do indicador | OPERACIONAL | — |
| TABELAENTIDADE | VARCHAR2(100) | Descrição da tabela da entidade | OPERACIONAL | — |
| DATA | DATE | Data | OPERACIONAL | — |
| VLLIQUIDO | NUMBER(18,6) | Valor liquido | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | Valor bonificado | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(3) | Codigo da filial | OPERACIONAL | — |
| VOLUMELIQUIDO | NUMBER(18,6) | Volume liquido | OPERACIONAL | — |
| LITRAGEMLIQUIDO | NUMBER(18,6) | Litragem liquido | OPERACIONAL | — |
| CODUSUR | NUMBER(8,0) | Matricula do usuário do sistema | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(8,0) | Código do supervisor | OPERACIONAL | — |
| CODGERENTE | NUMBER(8,0) | Código do gerente | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODCLI | NUMBER(9,0) | Código do cliente | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da seção | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do departamento | OPERACIONAL | — |
| PERCOM | NUMBER(18,6) | Percentual de comissão | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(2) | Tipo de movimentação | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número da sequência da meta | OPERACIONAL | — |
| VLLUCRO | NUMBER(15,6) | Valor do lucro | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Prazo médio | OPERACIONAL | — |
| NUMTRANSENTNFESTORNADA | NUMBER(10,0) | Número de transação da NF estornada | OPERACIONAL | — |
| VLVENDA | NUMBER(15,6) | Valor da venda | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Transação de entrada | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor do ST | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor do IPI | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor do FECP | OPERACIONAL | — |
| VLIPIBONIFIC | NUMBER(18,6) | Valor do IPI sobre o valor da bonificação | OPERACIONAL | — |
| VLSTBONIFIC | NUMBER(18,6) | Valor da ST sobre o valor da bonificação | OPERACIONAL | — |
| CODGERENTEREGIONAL | NUMBER(8,0) | Código do gerente regional | OPERACIONAL | — |
| CODGERENTENACIONAL | NUMBER(8,0) | Código do gerente nacional | OPERACIONAL | — |
| PESOLIQUIDO | NUMBER(18,6) | Peso total do produto multiplicado pela quantidade | OPERACIONAL | — |
| QTPRODUTO | NUMBER(20,6) | Quantidade de produtos | OPERACIONAL | — |
| VLDESCONTO | NUMBER(18,6) | Valor do desconto | OPERACIONAL | — |
| VLTABELA | NUMBER(18,6) | Valor de preço de tabela | OPERACIONAL | — |
| VLDEVOLUCAO | NUMBER(18,6) | Valor das devoluções | OPERACIONAL | — |
| CODPRACA | NUMBER(6,0) | Código da Praça | OPERACIONAL | — |
| VLFECPBONIFIC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLSTCOMISSAO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLIPICOMISSAO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLFECPCOMISSAO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
