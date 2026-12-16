# 📊 Tabela: PCBENEFICFORMULACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Transação de entrada | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Numero pedido req.insumos | CHAVE ESTRANGEIRA (FK) | [PCBENEFICMPI](PCBENEFICMPI.md) |
| CODPROD | NUMBER(10,0) | Codigo produto req.insumos | CHAVE ESTRANGEIRA (FK) | [PCBENEFICMPI](PCBENEFICMPI.md) |
| NUMSEQ | NUMBER(5,0) | Sequencia produto req.insumos | CHAVE ESTRANGEIRA (FK) | [PCBENEFICMPI](PCBENEFICMPI.md) |
| QTMATERIAPRIMA | NUMBER(18,6) | Quantidade de materia prima | OPERACIONAL | — |
| PRECOMATERIAPRIMA | NUMBER(18,6) | Preço da materia prima | OPERACIONAL | — |
| NUMPEDPA | NUMBER(10,0) | Numero pedido ordem beneficiamento | CHAVE ESTRANGEIRA (FK) | [PCBENEFICPAI](PCBENEFICPAI.md) |
| CODPRODPA | NUMBER(10,0) | Codigo produto ordem beneficiamento | CHAVE ESTRANGEIRA (FK) | [PCBENEFICPAI](PCBENEFICPAI.md) |
| NUMSEQPA | NUMBER(5,0) | Sequencia produto ordem beneficiamento | CHAVE ESTRANGEIRA (FK) | [PCBENEFICPAI](PCBENEFICPAI.md) |
| QTPRODUTOACABADO | NUMBER(18,6) | Quantidade de produto acabado | OPERACIONAL | — |
| PRECOPRODUTOACABADO | NUMBER(18,6) | Preço do produto acabado | OPERACIONAL | — |
| ALIQPROPORCAO | NUMBER(7,4) | Alíquota de rateio de custo | OPERACIONAL | — |
| QTSOBRA | NUMBER(18,6) | Quantidade de sobra de materia prima | OPERACIONAL | — |
| QTPERDA | NUMBER(18,6) | Quantidade de perda de materia prima | OPERACIONAL | — |
| PRECOPAFINAL | NUMBER(18,6) | Preço final do produto acabado | OPERACIONAL | — |
| CODBENEFICMPI | NUMBER(8,0) | Número sequencial formulação | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
