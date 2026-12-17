# 📊 Tabela: PCCIAPSALDOINICIAL

> **Descrição (Oracle):** Tabela de saldos iniciais para apuração do livro CIAP.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSALDO | NUMBER(6,0) | Indica o código saldo inicial. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| DATA | DATE | Indica o data da entrada. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Indica o número da nota. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | CHAVE PRIMÁRIA (PK) | — |
| VLCREDITO | NUMBER(12,2) | Indica o valor do crédito CIAP. | OPERACIONAL | — |
| DTTERMINOCIAP | DATE | Indica a data termino CIAP. | OPERACIONAL | — |
| VLRDEPRECACUMULADA | NUMBER(24,2) | Indica o valor da depreciação acumulada. | OPERACIONAL | — |
| VLRATUALBEM | NUMBER(24,2) | Indica o valor atual do bem. | OPERACIONAL | — |
| NUMPATRIMONIO | VARCHAR2(20) | Indica o número do patrimonio. | OPERACIONAL | — |
| DATABAIXA | DATE | Indica a data da baixa. | OPERACIONAL | — |
| TIPOBAIXA | VARCHAR2(2) | Indica o tipo da baixa. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Indica o número da transação de venda. | OPERACIONAL | — |
| TAXADEPRECIACAO | NUMBER(12,2) | Indica a taxa de depreciação. | OPERACIONAL | — |
| QTDTRANSFERIDA | NUMBER(16,4) | Quantidade transferida do bem. | OPERACIONAL | — |
| DATAULTDEPRECIACAO | DATE | Data da última depreciação. | OPERACIONAL | — |
| CODRESPONSAVELBEM | NUMBER(6,0) | Código responsável pelo bem. | OPERACIONAL | — |
| CODLOCALIZACAOBEM | NUMBER(6,0) | Código localização do bem. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código Fornecedor. | OPERACIONAL | — |
| TIPOMOVBEM | VARCHAR2(2) | Tipo de movimentação do bem | OPERACIONAL | — |
| CODBEMPRINCIPAL | NUMBER(6,0) | Código do bem principal | OPERACIONAL | — |
| VLRBEMRESIDUAL | NUMBER(22,2) | Valor residual | OPERACIONAL | — |
| VLCORRIGIDO | NUMBER(22,2) | Valor do bem corrigido | OPERACIONAL | — |
| VLCORRIGIDORES | NUMBER(22,2) | Valor residual corrigido | OPERACIONAL | — |
| TAXADEPRECIACAOCORRIGIDO | NUMBER(12,2) | Taxa de Depreciação valor corrigido | OPERACIONAL | — |
| VLRDEPRECACUMULADACORRIGIDO | NUMBER(22,2) | Valor da deprec. Acum. Pelo valor corrigido | OPERACIONAL | — |
| VLBEMATRIBUIDO | NUMBER(22,2) | Valor do bem atribuido | OPERACIONAL | — |
| VLRATRIBUIDORES | NUMBER(22,2) | Valor residual atribuido | OPERACIONAL | — |
| TAXADEPRECIACAOATRIBUIDO | NUMBER(12,2) | Taxa de Depreciação valor atribuido | OPERACIONAL | — |
| VLRDEPRECACUMULADAATRIBUIDO | NUMBER(22,2) | Valor da deprec. Acum. Pelo valor atribuido | OPERACIONAL | — |
| VLDIFALIQUOTA | NUMBER(16,2) | Valor diferencial de aliquota | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
