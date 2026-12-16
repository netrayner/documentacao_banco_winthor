# 📊 Tabela: PCSALDORCA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODUSUR | NUMBER(6,0) | Código do RCA. \|Campo do tipo numérico, de tamanho 6, sem casas decimais. | CHAVE PRIMÁRIA (PK) | — |
| VLSALDO | NUMBER(12,6) | Valor do saldo atual do RCA. \|Campo do tipo numérico, de tamanho 12, com 6 decimais. | OPERACIONAL | — |
| VLSALDOANT | NUMBER(12,6) | Valor do saldo anterior a última atualização. \|Campo do tipo numérico, de tamanho 12, com 6 decimais. | OPERACIONAL | — |
| SALDORESERVAANT | NUMBER(18,6) | Valor do saldo reserva do RCA anterior | OPERACIONAL | — |
| SALDORESERVAATUAL | NUMBER(18,6) | Valor do saldo reserva do RCA atual | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
