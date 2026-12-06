# 📊 Tabela: PCCARTACORRECAOC

### Estrutura de Colunas e Restrições

          Tabela                Coluna Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCARTACORRECAOC      NUMCARTACORRECAO NUMBER(10,0) Número Sequencial Identificador da Carta de Correção    CHAVE PRIMÁRIA (PK)                        —
PCCARTACORRECAOC          NUMTRANSACAO NUMBER(10,0)                   Número da Transação da Nota Fiscal            OPERACIONAL                        —
PCCARTACORRECAOC               ESPECIE  VARCHAR2(2)                          Espéci da Carta de Correção            OPERACIONAL                        —
PCCARTACORRECAOC             MOVIMENTO  VARCHAR2(1)                   Movimento da Nota Saída ou Entrada            OPERACIONAL                        —
PCCARTACORRECAOC     DATACARTACORRECAO         DATE                            Data da Carta de Correção            OPERACIONAL                        —
PCCARTACORRECAOC AMBIENTECARTACORRECAO  VARCHAR2(1)                        Ambienta da Carta de Correção            OPERACIONAL                        —
PCCARTACORRECAOC           SITUACAOCCE  NUMBER(5,0)                        Situação da Carta de Correção            OPERACIONAL                        —
PCCARTACORRECAOC              CHAVECCE VARCHAR2(65)                           Chave da Carta de Correção            OPERACIONAL                        —
PCCARTACORRECAOC          PROTOCOLOCCE VARCHAR2(20)                       Protocolo da Carta de Correção            OPERACIONAL                        —
PCCARTACORRECAOC    CODUSUARIOINCLUSAO  NUMBER(8,0)        Codigo do usuario que fez a carta de correção            OPERACIONAL                        —
PCCARTACORRECAOC   CODUSUARIOALTERACAO  NUMBER(8,0)    Codigo do usuario que alterou a carta de correção            OPERACIONAL                        —
PCCARTACORRECAOC       NUMEROSEQUENCIA  NUMBER(8,0)              Número de sequência de envio para sefaz            OPERACIONAL                        —
PCCARTACORRECAOC          ENVIADOEMAIL  VARCHAR2(1)                                    Enviado email Cce            OPERACIONAL                        —
PCCARTACORRECAOC               TIPODOC  NUMBER(1,0)                         Tipo documento NFE=0 e CTE=1            OPERACIONAL                        —
PCCARTACORRECAOC       VERSAOLAYOUTNFE  VARCHAR2(5)                 Versão do layout do arquivo na Sefaz            OPERACIONAL                        —
PCCARTACORRECAOC   CODIGONUMERICOCHAVE  VARCHAR2(8)                  Código númerico que compoem a chave            OPERACIONAL                        —
PCCARTACORRECAOC         TIPOIMPRESSAO  VARCHAR2(1)              Tipo de impressão (retrato ou paisagem)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*