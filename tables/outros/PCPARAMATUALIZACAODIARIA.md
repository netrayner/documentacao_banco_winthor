# 📊 Tabela: PCPARAMATUALIZACAODIARIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| BLOQUEARPRODFORALINHA | VARCHAR2(1) | Excluir produto FL sem estoque (Preecher DTEXCLUSAO) | OPERACIONAL | — |
| ZERAACUMULADORVENDADIA | VARCHAR2(1) | Zerar acumuladores Venda do Dia | OPERACIONAL | — |
| ARMAZENAACUMULADORESCXBANCO | VARCHAR2(1) | Armazenar Saldos Caixa Banco | OPERACIONAL | — |
| ARMAZENASALDOESTOQUE | VARCHAR2(1) | Armanenar Saldos Estoque | OPERACIONAL | — |
| ARMAZENASALDOESTOQUELOTE | VARCHAR2(1) | Armazenar Saldos Estoque de Lote | OPERACIONAL | — |
| CONSOLIDADADOSPLANOVOO | VARCHAR2(1) | Consolidação de Dados | OPERACIONAL | — |
| ATUALIZASALDOSFINANCEIROS | VARCHAR2(1) | Atualização dos Saldos Financeiros | OPERACIONAL | — |
| BLOQUEIADESBLOQUEIACLIENTE | VARCHAR2(1) | Bloqueia/Desbloqueia Clientes Automaticamente | OPERACIONAL | — |
| BLOQUEIACLIENTEINATIVO | VARCHAR2(1) | Bloqueia Clientes Inativos a mais de %s Dias | OPERACIONAL | — |
| RECALCPERCVENDAPESSOAFISICA | VARCHAR2(1) | Recálculo do % Venda para Pessoa Física | OPERACIONAL | — |
| ATUALIZARDTPROXIMAVISITA | VARCHAR2(1) | Atualização de Dt. Prox. Visita (Roteirização de Clientes) | OPERACIONAL | — |
| GERARLIVROSFISCAIS | VARCHAR2(1) | Geração dos Livros | OPERACIONAL | — |
| BLOQUEIACLIENTECHEQUEDEVOL | VARCHAR2(1) | Bloqueia Clientes com mais de %s Cheques Devolvidos nos últimos %s  Dias | OPERACIONAL | — |
| BLOQUEIACLIENTENOVOCHEQUEDEV | VARCHAR2(1) | Bloqueia Clientes Cadastrados nos últimos %s Dias que tiveram Cheques Devolvidos | OPERACIONAL | — |
| BLOQUEIALOTEVENCIMENTO | VARCHAR2(1) | Bloquear LOTES de acordo com XXX dias para o fim da validade | OPERACIONAL | — |
| EXCLUIRORCAMENTOEXPIRADO | VARCHAR2(1) | Excluir Orçamentos com Prazo Expirado | OPERACIONAL | — |
| BLOQUEIAFORNECVERBAVENCIADA | VARCHAR2(1) | Bloqueia/desbloqueia Fornecedores com Verbas Vencidas a mais de %s Dias | OPERACIONAL | — |
| ATUALIZADEVOLUCAOMES | VARCHAR2(1) | Atualizar Quantidade Devolvida no Mês | OPERACIONAL | — |
| RECALCQTRESERVQTPENDVENDA | VARCHAR2(1) | Recálculo da Qtde. Pendente e da Qtde. Reservada | OPERACIONAL | — |
| TITULOSAGENTECOBRANCAO | VARCHAR2(1) | Direcionar Títulos Vencidos entre Agentes de Cobrança | OPERACIONAL | — |
| BLOQUEARCLIENTEINATIVO | VARCHAR2(1) | Zera limites e altera cobrança para D para cliente inativos a mais de %s Dias | OPERACIONAL | — |
| ATUALIZARAGENDAFORNCEDOR | VARCHAR2(1) | Agenda Fornecedor | OPERACIONAL | — |
| RECALCULARCONTASPAGARPREVISTO | VARCHAR2(1) | Recálculo Contas a Pagar Previsto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
