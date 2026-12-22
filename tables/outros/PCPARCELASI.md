# 📊 Tabela: PCPARCELASI

> **Descrição (Oracle):** Tabela de Itens das Parcelas .

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPARCELA | NUMBER(6,0) | Código de relacionamento com a tabela PCPARCELASC, não é sequencial. | CHAVE ESTRANGEIRA (FK) | [PCPARCELASC](PCPARCELASC.md) |
| PRAZO | NUMBER(5,0) | Número de dias decorrente a data base informado pela rotina. | OPERACIONAL | — |
| SEQPARCELA | NUMBER(3,0) | Sequêncial do parcelamento | OPERACIONAL | — |
| PERCPESO | NUMBER(7,4) | Peso da parcela com relação ao valor total | OPERACIONAL | — |
| CALCIPIST | VARCHAR2(1) | Calcular Impostos (ST e IPI) na Parcela | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
