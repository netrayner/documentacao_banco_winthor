# 📊 Tabela: PCMOVFUNDOMULTIFILIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSCRFOR | NUMBER(18,0) | Campo para gravar a sequencia numéria que fará vinculo do registro com a pcmovcrfor. Este campo é chave-primária e chave estrangeira com a pcmovcrfor no campo NUMTRANSCRFOR . | OPERACIONAL | — |
| DATA | DATE | Campo para gravar a data e hora da movimentação; | OPERACIONAL | — |
| VLSALDOANTFORNEC | NUMBER(18,6) | Campo para gravar o valor do saldo do fundo multi-filial do fornecedor. | OPERACIONAL | — |
| VLSALDOANTCOMPRADOR | NUMBER(18,6) | Campo para gravar o valor do saldo do fundo multi-filial do comprador. | OPERACIONAL | — |
| OBSERVACOES | VARCHAR2(1000) | Campo para gravar a observação que foi digitada na rotina que está realizando a movimentação. | OPERACIONAL | — |
| ALIMENTAFUNDOMULTIFILIAL | VARCHAR2(1) | Campo para gravar o histórico do parâmetro da rotina 202. | OPERACIONAL | — |
| APLICAVERBAREBCUSTO | VARCHAR2(1) | Campo para gravar o histórico do parâmetro da rotina 202. | OPERACIONAL | — |
| CODFUNDO | NUMBER(6,0) | Campo para gravar o código do fundo multi-filial. | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(1) | Campo para gravar o tipo da movimentação se é entrada (E) ou saida (S). | OPERACIONAL | — |
| ROTINACAD | VARCHAR2(48) | Campo para gravar a rotina que realizou a operação. | OPERACIONAL | — |
| VALOR | NUMBER(18,6) | Campo para gravar o valor da movimentação. | OPERACIONAL | — |
| HISTORICOPADRAO | VARCHAR2(500) | Campo para gravar o histórico padrão da movimentação. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Campo para gravar a filial que está retirando do fundo | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Campo para gravar Usuario que realizaou a operação | OPERACIONAL | — |
| MAQUINA | VARCHAR2(80) | Campo para gravar maquina  que realizaou a operação | OPERACIONAL | — |
| NUMTRANSMOVFUNDO | NUMBER(20,0) | Campo para gravar transação da operação | OPERACIONAL | — |
| CODFORNEC | NUMBER(8,0) | Campo para gravar o codigo do fornecedor | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Campo para gravar o codigo do Comprador | OPERACIONAL | — |
| NUMVERBA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMAPLIC | NUMBER(8,0) | Coluna de referencia com a tabela pcaplicverba | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
