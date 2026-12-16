# 📊 Tabela: PCBONUSI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBONUS | NUMBER(10,0) | Descricao coluna NUMBONUS | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTNF | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| QTENTRADA | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| ENDERECADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTVALIDADE | DATE | Sem descrição | OPERACIONAL | — |
| CODFORNEC | NUMBER(9,0) | Descricao coluna CODFORNEC | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTSAIDA | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| QTESTGER | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| DTULTSAIDA | DATE | Sem descrição | OPERACIONAL | — |
| QTAVARIA | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| NUMBONO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PERCINTEIRO | NUMBER(6,3) | Sem descrição | OPERACIONAL | — |
| PERCQUEBRADO | NUMBER(6,3) | Sem descrição | OPERACIONAL | — |
| PERCIMPUREZA | NUMBER(6,3) | Sem descrição | OPERACIONAL | — |
| PERCVERMELHO | NUMBER(6,3) | Sem descrição | OPERACIONAL | — |
| PERCUMIDADE | NUMBER(6,3) | Sem descrição | OPERACIONAL | — |
| CODMOTIVO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| QTFALTA | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| QTEXCESSO | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| DIVERGENCIA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| OBSDIVERGENCIA | VARCHAR2(300) | Sem descrição | OPERACIONAL | — |
| TIPODIVERGENCIA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCSOLUCAODIVERGENCIA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTSOLUCAODIVERGENCIA | DATE | Sem descrição | OPERACIONAL | — |
| CONFERIDA | VARCHAR2(1) | Utilizado na rotina 1799. | OPERACIONAL | — |
| QTAVARIANF | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| TOLERANCIASHELFLIFE | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QTBLOQUEADALIBERADA | VARCHAR2(1) | Quantidade bloqueada liberada. | OPERACIONAL | — |
| DATAFABRICACAO | DATE | Indica a data de fabricação do item. | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | NÚmero de Sequencia | OPERACIONAL | — |
| QTDEPECAPESAGEM | NUMBER(8,0) | Qtde. peças na pesagem | OPERACIONAL | — |
| VALORTARAPORPECA | NUMBER(18,6) | Valor da tara por peça | OPERACIONAL | — |
| NUMLOTENF | VARCHAR2(15) | Lote origninal da nota de entrada | OPERACIONAL | — |
| QTENTRADACX | NUMBER(20,6) | Quantidade de entrada de caixas | OPERACIONAL | — |
| QTAVARIACX | NUMBER(20,6) | Quantidade de avaria em caixa no bônus | OPERACIONAL | — |
| QTENTCX | NUMBER(20,6) | Quantidade em caixa no bônus | OPERACIONAL | — |
| QTENTUN | NUMBER(20,6) | Quantidade em unidade no bônus | OPERACIONAL | — |
| QTAVARIAUN | NUMBER(20,6) | Quantidade de avaria em unidade no bônus | OPERACIONAL | — |
| EANCONF | NUMBER(20,0) | Código de Barra EAN | OPERACIONAL | — |
| DUNCONF | NUMBER(20,0) | Código de barras DUN | OPERACIONAL | — |
| LASTROCONF | NUMBER(10,4) | Lastro | OPERACIONAL | — |
| CAMADACONF | NUMBER(10,4) | Camada | OPERACIONAL | — |
| QTTOTPALCONF | NUMBER(8,2) | Total de paletes | OPERACIONAL | — |
| DADOSLOGISTICOS | VARCHAR2(1) | Informa se está ou não correto as informações de acordo com os dados logísticos do produto | OPERACIONAL | — |
| NUMVIASETIQUETA | NUMBER(2,0) | Número de vias da emissão de etiquetas | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Chave para rastreio do bonus | OPERACIONAL | — |
| NUMLOTEFAB | VARCHAR2(20) | Lote do fabricante | OPERACIONAL | — |
| NUMLOTEFORNEC | VARCHAR2(20) | Lote do fornecedor | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do depósito onde o estoque esta armazenado na filial | OPERACIONAL | — |
| QTAVARIADIGITA | NUMBER(20,6) | Quantidade de Avaria Digitado | OPERACIONAL | — |
| ITEMDESDOBRADO | VARCHAR2(1) | Indica se o item foi desdobrado nova linha | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Tipo de embalagem do pedido(M ou V) | OPERACIONAL | — |
| TRANSACAONOTADESDOBRALOTE | NUMBER(10,0) | NÚMERO TRANSAÇÃO DESDOBRAMENTO LOTE | OPERACIONAL | — |
| ID_PCBONUSINF | VARCHAR2(50) | ROWID da PCBONUSI original da NF | OPERACIONAL | — |
| QTNFORIG | NUMBER(20,6) | Quantidade original da nota de entrada. | OPERACIONAL | — |
| CODAVARIA | NUMBER(8,0) | Codigo de avaria da pcprodavaria | OPERACIONAL | — |
| CODFORNECAVARIA | NUMBER(6,0) | Código do fonecedor da avaria do bonus | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
