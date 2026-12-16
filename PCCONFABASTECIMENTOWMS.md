# 📊 Tabela: PCCONFABASTECIMENTOWMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODOPERACAO | NUMBER(4,0) | Código da operação | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição modelo abastecimento corretivo | OPERACIONAL | — |
| TIPOPRIORIDADEABASTECIMENTO | VARCHAR2(15) | Define o tipo da prioridade do abastecimento | OPERACIONAL | — |
| TIPOTRATAMENTOQTDEFRACIONADA | VARCHAR2(15) | Define o tipo do tratamento da quantidade fracionada | OPERACIONAL | — |
| TIPOABASTECIMENTOCORRETIVO | VARCHAR2(15) | Define o tipo do abastecimento corretivo | OPERACIONAL | — |
| ABASTECEPICKINGVENDAPELOMASTER | VARCHAR2(1) | Define se abastece o picking venda pelo master | OPERACIONAL | — |
| USAENDERECOPREPICKINGPARAVENDA | VARCHAR2(1) | Define se usa o endereço pré-picking para venda | OPERACIONAL | — |
| MOVIMENTACAOHORIZONTALVERTICAL | VARCHAR2(1) | Define se utiliza movimentação horizontal vertical | OPERACIONAL | — |
| ATIVO | CHAR(1) | Informa se o modelo de abastecimento está ativo | OPERACIONAL | — |
| CODCONTROLEACESSO | NUMBER(3,0) | Código controle de acesso ao modelo de abastecimento | OPERACIONAL | — |
| USAENDERECOLOJAABAST | CHAR(1) | Considerar estoque loja para abastecimento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
