# ⚙️ FUNCTION: F_QTDIASVENCIDOS

**Tabelas `PC*` referenciadas:** [PCDATAS](../tables/outros/PCDATAS.md), [PCDIASUTEIS](../tables/outros/PCDIASUTEIS.md)

### Comentários do Código (Oracle)

```text
Iniciando Variaveis
Somanando dias de carencia
Caso data pagamento seja menor que a data de vencimento
Loop Encontra o primeiro dia Util a partir da data de vencimento para realizar o calculo
Caso não encontre o dia deve assumir Dt.Atual - Dt.Vencimento
Obrigando que atenda a condição IF VDTVENCIMENTO <= PDATAATUAL THEN para realizar o calculo de dias
Se o dia não for util caminhar para o proximo dia
Obtendo o DtPagamento - DtVenciemnto para obter qtd dias atraso
```

### Assinaturas e Parâmetros

#### `F_QTDIASVENCIDOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PDATAVENC | IN | DATE |
| 2 | PDATAATUAL | IN | DATE |
| 3 | PCODCOBRANCA | IN | VARCHAR2 |
| 4 | PFILIAL | IN | VARCHAR2 |
| 5 | VUSADIAFILIALUTIL | IN | VARCHAR2 |
| 6 | PSOMACARENCIA | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
