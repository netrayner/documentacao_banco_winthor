# 📊 Tabela: PCPARAMATUALIZACAODIARIA

### Estrutura de Colunas e Restrições

                  Tabela                        Coluna Tipo/Tamanho                                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPARAMATUALIZACAODIARIA         BLOQUEARPRODFORALINHA  VARCHAR2(1)                             Excluir produto FL sem estoque (Preecher DTEXCLUSAO)            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA        ZERAACUMULADORVENDADIA  VARCHAR2(1)                                                  Zerar acumuladores Venda do Dia            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA   ARMAZENAACUMULADORESCXBANCO  VARCHAR2(1)                                                     Armazenar Saldos Caixa Banco            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA          ARMAZENASALDOESTOQUE  VARCHAR2(1)                                                         Armanenar Saldos Estoque            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA      ARMAZENASALDOESTOQUELOTE  VARCHAR2(1)                                                 Armazenar Saldos Estoque de Lote            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA        CONSOLIDADADOSPLANOVOO  VARCHAR2(1)                                                            Consolidação de Dados            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA     ATUALIZASALDOSFINANCEIROS  VARCHAR2(1)                                               Atualização dos Saldos Financeiros            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA    BLOQUEIADESBLOQUEIACLIENTE  VARCHAR2(1)                                    Bloqueia/Desbloqueia Clientes Automaticamente            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA        BLOQUEIACLIENTEINATIVO  VARCHAR2(1)                                     Bloqueia Clientes Inativos a mais de %s Dias            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA   RECALCPERCVENDAPESSOAFISICA  VARCHAR2(1)                                          Recálculo do % Venda para Pessoa Física            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA      ATUALIZARDTPROXIMAVISITA  VARCHAR2(1)                       Atualização de Dt. Prox. Visita (Roteirização de Clientes)            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA            GERARLIVROSFISCAIS  VARCHAR2(1)                                                               Geração dos Livros            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA    BLOQUEIACLIENTECHEQUEDEVOL  VARCHAR2(1)         Bloqueia Clientes com mais de %s Cheques Devolvidos nos últimos %s  Dias            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA  BLOQUEIACLIENTENOVOCHEQUEDEV  VARCHAR2(1) Bloqueia Clientes Cadastrados nos últimos %s Dias que tiveram Cheques Devolvidos            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA        BLOQUEIALOTEVENCIMENTO  VARCHAR2(1)                     Bloquear LOTES de acordo com XXX dias para o fim da validade            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA      EXCLUIRORCAMENTOEXPIRADO  VARCHAR2(1)                                            Excluir Orçamentos com Prazo Expirado            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA   BLOQUEIAFORNECVERBAVENCIADA  VARCHAR2(1)          Bloqueia/desbloqueia Fornecedores com Verbas Vencidas a mais de %s Dias            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA          ATUALIZADEVOLUCAOMES  VARCHAR2(1)                                            Atualizar Quantidade Devolvida no Mês            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA     RECALCQTRESERVQTPENDVENDA  VARCHAR2(1)                                 Recálculo da Qtde. Pendente e da Qtde. Reservada            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA        TITULOSAGENTECOBRANCAO  VARCHAR2(1)                            Direcionar Títulos Vencidos entre Agentes de Cobrança            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA        BLOQUEARCLIENTEINATIVO  VARCHAR2(1)    Zera limites e altera cobrança para D para cliente inativos a mais de %s Dias            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA      ATUALIZARAGENDAFORNCEDOR  VARCHAR2(1)                                                                Agenda Fornecedor            OPERACIONAL                        —
PCPARAMATUALIZACAODIARIA RECALCULARCONTASPAGARPREVISTO  VARCHAR2(1)                                                Recálculo Contas a Pagar Previsto            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*