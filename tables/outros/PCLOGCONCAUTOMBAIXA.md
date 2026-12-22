# 📊 Tabela: PCLOGCONCAUTOMBAIXA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODOPER | NUMBER(10,0) | Sequencial para identificar as baixas realizadas. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial do título baixado. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação do título baixado. | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Prestação do título baixado. | OPERACIONAL | — |
| NUMTRANS | NUMBER(10,0) | Número da transação do lançamento de DNI conciliado. | OPERACIONAL | — |
| VALORCR | NUMBER(18,6) | Valor do título baixado. | OPERACIONAL | — |
| VALORLANC | NUMBER(18,6) | Valor do lançamento de DNI conciliado. | OPERACIONAL | — |
| DATA | DATE | Dara e Hora da baixa e conciliação. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do funcionário da baixa e conciliação automática. | OPERACIONAL | — |
| OPERACAO | VARCHAR2(20) | Indica a operação que gerou a baixa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
