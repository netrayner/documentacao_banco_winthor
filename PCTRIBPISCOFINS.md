# 📊 Tabela: PCTRIBPISCOFINS

> **Descrição (Oracle):** Cadastro de Tributação de PIS/COFINS.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da figura tributária para cálculo do PIS/COFINS | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAOTRIBPISCOFINS | VARCHAR2(40) | Descrição Tributação PIS/COFINS | OPERACIONAL | — |
| CONSIDERAVLFIXOLIT | VARCHAR2(1) | Considera Valor Fixo (Litragem) | OPERACIONAL | — |
| UTILIZAPERCPISCOFINSDIFCONS | VARCHAR2(1) | Utiliza percentuais diferentes de PIS/COFINS para venda consumo | OPERACIONAL | — |
| CONSIDERAPRECOMERC | VARCHAR2(1) | Considera Preço da mercadoria | OPERACIONAL | — |
| CONSIDERAPAUTA | VARCHAR2(1) | Considera Pauta | OPERACIONAL | — |
| VLPAUTAPIS | NUMBER(18,6) | Valor da Pauta do PIS | OPERACIONAL | — |
| VLPAUTACOFINS | NUMBER(18,6) | Valor da Pauta do COFINS | OPERACIONAL | — |
| CONSIDERAIPI | VARCHAR2(1) | Considera IPI | OPERACIONAL | — |
| CONSIDERAST | VARCHAR2(1) | Considera ST | OPERACIONAL | — |
| CONSIDERAOUTRASDESP | VARCHAR2(1) | Considera Outras despesas | OPERACIONAL | — |
| CONSIDERAFRETE | VARCHAR2(1) | Considera Frete lançado na Nota Fiscal | OPERACIONAL | — |
| CONSIDERASUFRAMA | VARCHAR2(1) | Considera Deduzir valor do Suframa | OPERACIONAL | — |
| RETERPISCOFINS | VARCHAR2(1) | Valor a ser retido do preço da mercadoria (Deduzido) | OPERACIONAL | — |
| PERCPIS | NUMBER(8,4) | Percentual PIS | OPERACIONAL | — |
| PERCCOFINS | NUMBER(8,4) | Percentual COFINS | OPERACIONAL | — |
| SITTRIBUT | NUMBER(6,0) | Código Situação Tributária | OPERACIONAL | — |
| PERCPISCALCDI | NUMBER(8,4) | Percentual PIS para Cálculo DI | OPERACIONAL | — |
| PERCCOFINSCALCDI | NUMBER(6,2) | Percentual COFINS para cálculo DI | OPERACIONAL | — |
| BASEPISCOFINSLIT | NUMBER(18,6) | Base PIS/COFINS Litragem | OPERACIONAL | — |
| VLPISLIT | NUMBER(18,6) | Valor PIS Litragem | OPERACIONAL | — |
| VLCOFINSLIT | NUMBER(18,6) | Valor COFINS Litragem | OPERACIONAL | — |
| MENSAGEMGERAL | VARCHAR2(200) | Mensagem de Informações Gerais | OPERACIONAL | — |
| PERCPISCONSUMO | NUMBER(8,4) | Percentual PIS para consumo | OPERACIONAL | — |
| PERCCOFINSCONSUMO | NUMBER(8,4) | Percentual COFINS para consumo | OPERACIONAL | — |
| SITTRIBUTCONSUMO | NUMBER(6,0) | Código CST para consumo | OPERACIONAL | — |
| MENSAGEMCONSUMO | VARCHAR2(200) | Mensagem para consumo | OPERACIONAL | — |
| CONSIDERADIFALIQUOTA | VARCHAR2(1) | Considerar Dif. Alíquota | OPERACIONAL | — |
| SITTRIBUTDEV | NUMBER(3,0) | Cod. Situação Tributária do PIS/COFINS | OPERACIONAL | — |
| SITTRIBUTCONSUMODEV | NUMBER(3,0) | CST PIS/COFINS Consumo | OPERACIONAL | — |
| CONSIDERADIFALIQ | VARCHAR2(1) | Considera Diferencial Alíquota | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Gera a base do PIS/COFINS sem alíquota | OPERACIONAL | — |
| ALIQREDUCAOPIS | NUMBER(12,4) | % de Redução de Alíquota de PIS | OPERACIONAL | — |
| ALIQREDUCAOCOFINS | NUMBER(12,4) | % de Redução Alíquota da COFINS | OPERACIONAL | — |
| CONSIDERAPAUTAMINIMA | VARCHAR2(1) | Considerar Pauta Minima | OPERACIONAL | — |
| SITTRIBUTPAUTAMIN | NUMBER(3,0) | CST PIS/COFINS Saídas Pauta Mínima | OPERACIONAL | — |
| SITTRIBUTDEVPAUTAMIN | NUMBER(3,0) | CST PIS/COFINS Dev. Pauta Mínima | OPERACIONAL | — |
| IDENTIFICARTRIB | VARCHAR2(130) | Indentificação do arquivo importado | OPERACIONAL | — |
| ZERARBCCSTST | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCREDBASCALPC | NUMBER(12,4) | Perc. de red. base de cálculo PIS/COFINS | OPERACIONAL | — |
| CODEXCTRIBPISCOFINS | NUMBER(4,0) | Código de exceção do PIS/COFINS | OPERACIONAL | — |
| EXCLUIRICMSBASEPISCOFINS | VARCHAR2(1) | Exclui o valor do icms da base do pis/cofins | OPERACIONAL | — |
| EXCLUIRDIFALBASEPISCOFINS | VARCHAR2(1) | Campo responsável por definir a exclusão do DIFAL da base do pis/cofins | OPERACIONAL | — |
| DTULTALTER | DATE | Data de alteração | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteração | OPERACIONAL | — |
| EXCLUIRICMSSTBCRBASEPISCOFINS | VARCHAR2(1) | Define a exclução do ICMS ST BCR da base do PIS/COFIN. | OPERACIONAL | — |
| EXCLUIRVLICMSBCRBASEPISCOFINS | VARCHAR2(1) | Excluir valor do ICMS BCR base cálculo do PIS/COFINS | OPERACIONAL | — |
| LC22425 | VARCHAR2(1) | Figura sujeita a Lei Compl. 224/25 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
