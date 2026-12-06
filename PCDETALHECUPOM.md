# 📊 Tabela: PCDETALHECUPOM

### Estrutura de Colunas e Restrições

        Tabela           Coluna Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDETALHECUPOM        CODFILIAL  VARCHAR2(2)               Cdigo da filial.            OPERACIONAL                        —
PCDETALHECUPOM         NUMCAIXA  NUMBER(4,0)               Número do caixa.            OPERACIONAL                        —
PCDETALHECUPOM   NUMCAIXAFISCAL  NUMBER(4,0)                 número do ecf.            OPERACIONAL                        —
PCDETALHECUPOM              COO  NUMBER(6,0) contador de ordem de operação.            OPERACIONAL                        —
PCDETALHECUPOM              CCF  NUMBER(6,0)      contador de cupom fiscal.            OPERACIONAL                        —
PCDETALHECUPOM              GNF  NUMBER(6,0)     contador geral não fiscal.            OPERACIONAL                        —
PCDETALHECUPOM           CODCOB  VARCHAR2(4)            código de cobrança.            OPERACIONAL                        —
PCDETALHECUPOM        VALORPAGO NUMBER(12,2)                    valor pago.            OPERACIONAL                        —
PCDETALHECUPOM INDICADORESTORNO  VARCHAR2(1)          indicador de estorno.            OPERACIONAL                        —
PCDETALHECUPOM     VALORESTORNO NUMBER(12,2)              valor do estorno.            OPERACIONAL                        —
PCDETALHECUPOM         EXPORTOU  VARCHAR2(1)                     exportado.            OPERACIONAL                        —
PCDETALHECUPOM             TIPO  VARCHAR2(1) Tipo de sangria ou suprimento.            OPERACIONAL                        —
PCDETALHECUPOM             DATA         DATE            Data do lançamento.            OPERACIONAL                        —
PCDETALHECUPOM        IMPORTADO  VARCHAR2(1)        Importado [S]sim [N]não            OPERACIONAL                        —
PCDETALHECUPOM         CODBANCO  NUMBER(4,0)               Código do banco.            OPERACIONAL                        —
PCDETALHECUPOM          CODFUNC  NUMBER(8,0)          Código do funcionario            OPERACIONAL                        —
PCDETALHECUPOM       ROTINALANC VARCHAR2(48) ROTINA QUE GRAVOU A INFORMACAO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*