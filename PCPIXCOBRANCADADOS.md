# 📊 Tabela: PCPIXCOBRANCADADOS

### Estrutura de Colunas e Restrições

            Tabela             Coluna   Tipo/Tamanho                                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPIXCOBRANCADADOS             FILIAL    VARCHAR2(2)                                                         Código da filial            OPERACIONAL                        —
PCPIXCOBRANCADADOS               LINK  VARCHAR2(250)                                         URL do endereço do QRCODE gerado            OPERACIONAL                        —
PCPIXCOBRANCADADOS             QRCODE VARCHAR2(4000)                                                QRCODE retornado pela API            OPERACIONAL                        —
PCPIXCOBRANCADADOS NUMTRANSPAGDIGITAL  VARCHAR2(100)                   Número da transação digital retornada pelo API do PIX     CHAVE PRIMÁRIA (PK)                        —
PCPIXCOBRANCADADOS         VENCIMENTO   TIMESTAMP(6)                                            Data de vencimento do título             OPERACIONAL                        —
PCPIXCOBRANCADADOS          DESCRICAO VARCHAR2(4000)                                         Descrição das informações do PIX            OPERACIONAL                        —
PCPIXCOBRANCADADOS      NUMTRANSVENDA   VARCHAR2(30)                 Número da transação do título a receber vinculado ao PIX            OPERACIONAL                        —
PCPIXCOBRANCADADOS              PREST    VARCHAR2(2)                           Número da prestação do título vinculado ao PIX            OPERACIONAL                        —
PCPIXCOBRANCADADOS              JUROS   NUMBER(10,2)                                            Juros vinculado ao Pix gerado            OPERACIONAL                        —
PCPIXCOBRANCADADOS      EMAIL_ENVIADO    VARCHAR2(1) Informação se o email foi ou não enviado com os dados da cobrança do PIX            OPERACIONAL                        —
PCPIXCOBRANCADADOS          EXPIRACAO   TIMESTAMP(6)                                             Data de expiração do título             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*