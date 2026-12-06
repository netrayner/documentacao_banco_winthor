# 📊 Tabela: PCLOGFLUXOCONF

### Estrutura de Colunas e Restrições

        Tabela      Coluna Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGFLUXOCONF      NUMCAR NUMBER(10,0)                Numero do carregamento do conferido.            OPERACIONAL                        —
PCLOGFLUXOCONF      NUMPED NUMBER(10,0)                         Numero do pedido conferido.            OPERACIONAL                        —
PCLOGFLUXOCONF     CODPROD  NUMBER(6,0)                        Código do produto conferido.            OPERACIONAL                        —
PCLOGFLUXOCONF CODFUNCCONF  NUMBER(8,0)                     Codigo do conferente do pedido.            OPERACIONAL                        —
PCLOGFLUXOCONF  CODFUNCSEP  NUMBER(8,0)                      Codigo do separador do pedido.            OPERACIONAL                        —
PCLOGFLUXOCONF QTCONFERIDA NUMBER(20,6)                    Quantidade conferida do produto.            OPERACIONAL                        —
PCLOGFLUXOCONF    DATACONF         DATE                Data/hora de conferencia do produto.            OPERACIONAL                        —
PCLOGFLUXOCONF     NUMLOTE VARCHAR2(15) Lote atribuido na conferência dos itens do produto.            OPERACIONAL                        —
PCLOGFLUXOCONF    NUMCAIXA VARCHAR2(10)                                    Numero da caixa.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*