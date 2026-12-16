# 📊 Tabela: PCMOVINSERVIVEL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMOVINSERVIVEL | NUMBER(6,0) | Código sequencial para identificação de movimento de inservível | CHAVE PRIMÁRIA (PK) | — |
| CODMOVINSERVIVELORIGEM | NUMBER(6,0) | Código do movimento de origem identifica as movimentações referentes a um débito existente | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código de identificação de cliente | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código de identificação de filial | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código de identificação do produto | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Código de identificação do pedido | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do registro | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade somente quando for registro débito | OPERACIONAL | — |
| SALDOKG | NUMBER(12,6) | Saldo de Carcaça em (KG): Caso tenha desconto em carcaça no pedido | OPERACIONAL | — |
| SALDOVL | NUMBER(18,6) | Saldo de Carcaça em Valor R$: Caso tenha desconto em carcaça no pedido | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data da exclusão lógica | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Status da movimentação | OPERACIONAL | — |
| TIPOMOVIMENTO | VARCHAR2(3) | Tipo de movimentação realizada, DDC = Débito desconto carcaça, CDC = Credito desconto carcaça, CCR = Credito contas a receber | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
