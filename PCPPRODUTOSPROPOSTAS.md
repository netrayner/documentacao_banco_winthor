# 📊 Tabela: PCPPRODUTOSPROPOSTAS

### Estrutura de Colunas e Restrições

              Tabela                         Coluna  Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPPRODUTOSPROPOSTAS                      CODEDITAL   NUMBER(9,0)                 Códigoedital.    CHAVE PRIMÁRIA (PK)                        —
PCPPRODUTOSPROPOSTAS                        CODPROD   NUMBER(9,0)                Códigoproduto.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS                           LOTE  VARCHAR2(10)                         Lote.    CHAVE PRIMÁRIA (PK)                        —
PCPPRODUTOSPROPOSTAS                    NUMERO_ITEM   NUMBER(9,0)                 Numerodoitem.    CHAVE PRIMÁRIA (PK)                        —
PCPPRODUTOSPROPOSTAS                     TIPO_PRECO       CHAR(1)                    Tipopreço.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS               CUSTO_NO_EMPENHO  NUMBER(18,6)               Custonoempenho.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS                      EMPENHADO       CHAR(1)                    Empenhado.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS               GANHOU_LICITACAO       CHAR(1)              Ganhoulicitação.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS             OBSERVACAO_EMPENHO VARCHAR2(100)          Observaçãodeempenho.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS              PERCENTUAL_COFINS  NUMBER(18,6)             Percentualcofins.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS            PERCENTUAL_COMISSAO  NUMBER(18,6)           Percentualcomissão.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS PERCENTUAL_CONTRIBUICAO_SOCIAL  NUMBER(18,6) Percentualcontribuiçãosocial.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS                PERCENTUAL_CPMF  NUMBER(18,6)               PercentualCPMF.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS          PERCENTUAL_CUSTO_FIXO  NUMBER(18,6)          Percentualcustofixo.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS     PERCENTUAL_DESCONTO_COMPRA  NUMBER(18,6)     Percentualdescontocompra.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS               PERCENTUAL_FRETE  NUMBER(18,6)              Percentualfrete.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS         PERCENTUAL_FRETE_VENDA  NUMBER(18,6)         Percentualfretevenda.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS         PERCENTUAL_ICMS_COMPRA  NUMBER(18,6)         PercentualICMScompra.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS          PERCENTUAL_ICMS_VENDA  NUMBER(18,6)          PercentualICMSvenda.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS                 PERCENTUAL_IPI  NUMBER(18,6)                PercentualIPI.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS                  PERCENTUAL_IR  NUMBER(18,6)                 PercentualIR.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS               PERCENTUAL_LUCRO  NUMBER(18,6)            Percentualdelucro.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS                 PERCENTUAL_PIS  NUMBER(18,6)                PercentualPIS.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS      PERCENTUAL_REPASSE_COMPRA  NUMBER(18,6)      Percentualrepassecompra.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS            PERCENTUAL_RETENCAO  NUMBER(18,6)           Percentualretenção.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS                   PRECO_COMPRA  NUMBER(18,6)                  Preçocompra.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS                  PRECO_INICIAL  NUMBER(18,6)                 Preçoinicial.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS                   PRECO_MINIMO  NUMBER(18,6)                  Preçominimo.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS                    PRECO_VENDA  NUMBER(18,6)                   Preçovenda.            OPERACIONAL                        —
PCPPRODUTOSPROPOSTAS          QTD_ACRESCIMO_EMPENHO  NUMBER(10,0) Quantidadeacrescimodeempenho.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*