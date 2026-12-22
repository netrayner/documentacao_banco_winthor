# 📊 Tabela: PCINT_ENVIO_OR_H

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ORDEMRECEBIMENTO | NUMBER(7,0) | Número da OR | OPERACIONAL | — |
| ANO | VARCHAR2(4) | Ano de movimentação | OPERACIONAL | — |
| MES | VARCHAR2(2) | Mês da movimentação | OPERACIONAL | — |
| DIA | VARCHAR2(2) | Dia da movimentação | OPERACIONAL | — |
| HORA | VARCHAR2(8) | Hora da movimentação | OPERACIONAL | — |
| CNPJ | VARCHAR2(14) | CNPJ do Depositante | OPERACIONAL | — |
| CODTRANSP | VARCHAR2(6) | Codigo Transportadora | OPERACIONAL | — |
| CLASSIFICACAO | VARCHAR2(10) | Classificacao Veiculo | OPERACIONAL | — |
| PLACA | VARCHAR2(8) | Placa | OPERACIONAL | — |
| MOTORISTA | VARCHAR2(30) | Motorista | OPERACIONAL | — |
| QTDEVOLUME | VARCHAR2(3) | Qtde Volume | OPERACIONAL | — |
| PESO | VARCHAR2(9) | Peso | OPERACIONAL | — |
| TIPORECEBIMENTO | VARCHAR2(1) | Tipo de Recebimento | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Determina se o status da linha de registro, podendo o status definir se houve integração, se houve erro na tentativa de integração ou se está aguardando integração. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação a ser gravada quando a integração resultar em erro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
