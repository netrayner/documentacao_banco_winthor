# 📊 Tabela: PCLOGDEBCRED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data o lançamento | OPERACIONAL | — |
| DTBLOQUEIO | DATE | Data do bloqueio | OPERACIONAL | — |
| DTBLOQCOMIS | DATE | Data bloqueio da comissão | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Codigo do funcionário que fez o lançamento | OPERACIONAL | — |
| CODIGO | NUMBER(8,0) | Código do gerente ou supervisor | OPERACIONAL | — |
| ROTINA | NUMBER(6,0) | Código da rotina | OPERACIONAL | — |
| VLCORRENTE | NUMBER(22,6) | Valor do conta corrente | OPERACIONAL | — |
| VLLIMCRED | NUMBER(22,6) | Valor do limite de crédito | OPERACIONAL | — |
| VLCORRENTEANT | NUMBER(22,6) | Valor do conta corrente anterior | OPERACIONAL | — |
| VLLIMCREDANT | NUMBER(22,6) | Valor do limite de crédito anterior | OPERACIONAL | — |
| HISTORICO | VARCHAR2(300) | Histórico do lançamento | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido de venda | OPERACIONAL | — |
| POSICAO | VARCHAR2(1) | Posição do pedido de venda | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de transação de entrada | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número de sequeência no pedido | OPERACIONAL | — |
| HISTORICO2 | VARCHAR2(300) | Histório do motivo da lateração | OPERACIONAL | — |
| VLDIFERENCA | NUMBER(22,6) | Valor da diferença entre o valor atual e anterior | OPERACIONAL | — |
| VLRESERVA | NUMBER(22,6) | Valor da reserva | OPERACIONAL | — |
| PERCSALDORESERVA | NUMBER(22,6) | Percentual do saldo da reserva | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| PVENDA | NUMBER(22,6) | Preço de venda | OPERACIONAL | — |
| ST | NUMBER(22,6) | Valor do ST | OPERACIONAL | — |
| PBASERCA | NUMBER(22,6) | Preço do PBASE rca, usando para comparação com pVENDA | OPERACIONAL | — |
| STPBASERCA | NUMBER(22,6) | ST do preço base do RCA | OPERACIONAL | — |
| PTABELA | NUMBER(22,6) | Preço tabela | OPERACIONAL | — |
| STPTABELA | NUMBER(22,6) | ST do preço de tabela | OPERACIONAL | — |
| BONIFC | NUMBER(22,6) | Indica se o item o bonificado | OPERACIONAL | — |
| QT | NUMBER(22,6) | Quantidade do prdouto | OPERACIONAL | — |
| USADEBCREDBRINDE | VARCHAR2(1) | Usa débito e crédito brinde | OPERACIONAL | — |
| MOVIMENTACAOCONTACORRENTE | VARCHAR2(1) | Movimenta conta corrente | OPERACIONAL | — |
| AUTORIZEDICAOITEMPEDMED | VARCHAR2(1) | Autoriza edição no item do pedido do medicamentos | OPERACIONAL | — |
| MOTIVOAUTORIZEDICAOITEMPEDMED | VARCHAR2(200) | Movito da autorização da edição do item de pedido medicamento | OPERACIONAL | — |
| CODFUNCAUTORIZEDICAOITEMPEDMED | NUMBER(8,0) | Codigo do funcionário que editou o item do pedido medicamento | OPERACIONAL | — |
| TIPOCONTACORRENTE | VARCHAR2(1) | Tipo de conta corrente a ser movimentado: RCA,Gerente ou Supervisor | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
