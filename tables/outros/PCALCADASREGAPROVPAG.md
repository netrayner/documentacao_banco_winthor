# 📊 Tabela: PCALCADASREGAPROVPAG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial do lançamento e do item da alçada | CHAVE ESTRANGEIRA (FK) | [PCALCADASAPROVPAGI](PCALCADASAPROVPAGI.md) |
| CODALCADA | NUMBER(10,0) | Código da alçada vinculada ao item da alçada que gerou a autorização | CHAVE ESTRANGEIRA (FK) | [PCALCADASAPROVPAGI](PCALCADASAPROVPAGI.md) |
| CODALCADAITEM | NUMBER(10,0) | Código do item da alçada que gerou a autorização | CHAVE ESTRANGEIRA (FK) | [PCALCADASAPROVPAGI](PCALCADASAPROVPAGI.md) |
| RECNUM | NUMBER(10,0) | Número do lançamento que utilizou o item da alçada | OPERACIONAL | — |
| VALOR | NUMBER(16,4) | Valor do lançamento | OPERACIONAL | — |
| VLLIMITELANC | NUMBER(16,4) | Valor limite definido no item da alçada do pagamento | OPERACIONAL | — |
| VLSALDODIA | NUMBER(16,4) | Saldo restante gerado a partir do uso do limite total do item de alçada | OPERACIONAL | — |
| CODFUNCAUT | NUMBER(10,0) | Código do usuário que autorizou e utilizou o item da alcada | OPERACIONAL | — |
| DTREG | DATE | Data e hora do momento em que o lançamento foi autorizado | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Operação de "A" para autorização ou "D" desautorização do lançamento | OPERACIONAL | — |
| DTALCADAORIGEM | VARCHAR2(2) | Data do registro de autorização do lançamento no momento da desautorização. | OPERACIONAL | — |
| CALCULARSALDO | VARCHAR2(1) | Determina se o registro entrará ou não no calculo do saldo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
