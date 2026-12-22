# ⚙️ PROCEDURE: P_ATUALIZAR_REG0205_SPED

**Tabelas `PC*` referenciadas:** [PCCONTROLEINTERNO](../tables/outros/PCCONTROLEINTERNO.md), [PCLOGFISCAL](../tables/fiscal/PCLOGFISCAL.md), [PCMOV](../tables/vendas/PCMOV.md), [PCPRODUT](../tables/core/PCPRODUT.md)

### Comentários do Código (Oracle)

```text
,RESULTADO OUT VARCHAR2
PROCEDURE IMPLEMENTADA EM 31/05/2019 PARA MANIPULAÇÃO DOS LOGS REGISTRADOS EM ALTERAÇÕES NA DESCRIÇÃO / CÓDIGO DO PRODUTO
Declaração de variaveis de  uso interno.
LISTA DE PROCESSOS --
PROCESSO 1.00 - Processando itens que foram alterados no mesmo dia várias vezes. Será considerado somente um lançamento.
Neste processo todos os lançamentos com PCLOGFISCAL.REGSITRO = BKPLIXO indica os logs originais que foram manipulados para um
único lançamento.
PROCESSO 1.01 - Ajuste lancamentos gravados com DATA > DTSPED e/ou DTSPED no ultimo dia do período(Validador nao permite)
PROCESSO 2 - Processando itens pela 1º Vez gravando por Filial e que contenham Data >= 31/12/2018
PROCESSO 3 - Processando itens registrados no período em processamento.
Neste processo os registros ficam com a OBS = P3 e o campo PCLOGFISCAL.REGISTRO = BKP-205 indica q essa linha é um bkp da linha original.
Outra linha é gerada com a coluna REGISTRO = REG0205
PROCESSO 4 - Reprocessando itens que ja contem filial e nao contem o DTSPED
PROCESSO 4.1 - Reprocessando itens que ja contem filial e nao contem o DTSPED dentro do período
PROCESSO 5 - Preencher DTinicial e DTfinal - 1º VEZ
PROCESSO 6 - Preencher DTinicial e DTfinal do periodo processado (por filial)
PROCESSO Ajuste 2 - Ajustar sempre que houver DTSPED no último dia do Mes. - Implementado em 20/07/2020
PROCESSO Ajuste 3 - Ajustar DTINICIAL quando este estiver maior que DTFINAL.
Implementada em 31/07/2019 - Gleibe (Processo de atualização do log PCPRODUT.CODINTERNO)
002 - Processo_CodInterno - Processar log do período inserindo por filial.
003 - ProcessoCodInterno - Inserir datas de movimentação anterior, posterior e Dtsped
004 - ProcessoCodInterno - Pesquisar DTSPED dos registros anteriores com dtmovant e sem dtsped.
Procedure utilizada no processo do log PCPRODUT.DESCRICAO
```

### Assinaturas e Parâmetros

#### `P_ATUALIZAR_REG0205_SPED`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DATA1 | IN | DATE |
| 3 | P_DATA2 | IN | DATE |

---
*Documentação gerada automaticamente.*
