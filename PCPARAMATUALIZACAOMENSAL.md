# 📊 Tabela: PCPARAMATUALIZACAOMENSAL

### Estrutura de Colunas e Restrições

                  Tabela                         Coluna Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPARAMATUALIZACAOMENSAL           INICMESCONSOLIDARANT  VARCHAR2(1) Inicializar Venda do Mês e Consolidar Mês Anterior            OPERACIONAL                        —
PCPARAMATUALIZACAOMENSAL      CONSOLIDARDADOSHISTORICOS  VARCHAR2(1)                   Consolidação de Dados Históricos            OPERACIONAL                        —
PCPARAMATUALIZACAOMENSAL      ATUALIZARBALANCETE12MESES  VARCHAR2(1)                       Atualizar Balancete 12 Meses            OPERACIONAL                        —
PCPARAMATUALIZACAOMENSAL          CONSOLIDARDADOSVENDAS  VARCHAR2(1)                         Consolidar dados de vendas            OPERACIONAL                        —
PCPARAMATUALIZACAOMENSAL           ATUALIZARABCCLIENTES  VARCHAR2(1)               Atualizar Classificação ABC Clientes            OPERACIONAL                        —
PCPARAMATUALIZACAOMENSAL           ATUALIZARABCPRODUTOS  VARCHAR2(1)               Atualizar Classificação ABC Produtos            OPERACIONAL                        —
PCPARAMATUALIZACAOMENSAL       ATUALIZARABCFORNECEDORES  VARCHAR2(1)           Atualizar Classificação ABC Fornecedores            OPERACIONAL                        —
PCPARAMATUALIZACAOMENSAL         CANCELARPEDIDOSCOMPRAS  VARCHAR2(1)              Cancelar Pedidos de Compras Pendentes            OPERACIONAL                        —
PCPARAMATUALIZACAOMENSAL         ATUALIZACASUBCLASSEABC  VARCHAR2(1)                           Atualizar Sub Classe ABC            OPERACIONAL                        —
PCPARAMATUALIZACAOMENSAL GERARPOSANALITICACONTASRECEBER  VARCHAR2(1)           Gerar Posição Anatítica Contas A Receber            OPERACIONAL                        —
PCPARAMATUALIZACAOMENSAL                ABCPRODUTOPERCA NUMBER(10,2)            Porcentagem A Classificação ABC Produto            OPERACIONAL                        —
PCPARAMATUALIZACAOMENSAL                ABCPRODUTOPERCB NUMBER(10,2)            Porcentagem B Classificação ABC Produto            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*