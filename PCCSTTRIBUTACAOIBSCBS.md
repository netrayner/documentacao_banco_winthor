# 📊 Tabela: PCCSTTRIBUTACAOIBSCBS

### Estrutura de Colunas e Restrições

               Tabela                     Coluna   Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCSTTRIBUTACAOIBSCBS      CODSITUACAOTRIBUTARIA    VARCHAR2(3)                        Código do situação tributária    CHAVE PRIMÁRIA (PK)                        —
PCCSTTRIBUTACAOIBSCBS      DESSITUACAOTRIBUTARIA  VARCHAR2(100)                     Descrição da situação Tributária            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS          TRIBUTACAOREGULAR    VARCHAR2(3)                                   Tributação Regular            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS               REDUCAOBCCST    VARCHAR2(3)                                    Redução de BC CST            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS          REDUCAODEALIQUOTA    VARCHAR2(3)                                  Redução de Alíquota            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS     TRANSFERENCIADECREDITO    VARCHAR2(3)                             Transferência de Crédito            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                DIFERIMENTO    VARCHAR2(3)                                          Diferimento            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                 MONOFASICA    VARCHAR2(3)                                           Monofásica            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS     CREDITOPRESUMIDOIBSZFM    VARCHAR2(3)          Crédito Presumido IBS Zona Franca de Manaus            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS        AJUSTEDECOMPETENCIA    VARCHAR2(3)                                Ajuste de Competência            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS CODCLASSIFICACAOTRIBUTARIA    VARCHAR2(6)                   Código da Classificação Tributaria    CHAVE PRIMÁRIA (PK)                        —
PCCSTTRIBUTACAOIBSCBS DESCLASSIFICACAOTRIBUTARIA VARCHAR2(1500)      Descrição do Código da Classificação Tributaria            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS       PERCENTUALREDUCAOIBS    NUMBER(7,4)                               Percentual Redução IBS            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS       PERCENTUALREDUCAOCBS    NUMBER(7,4)                               Percentual Redução CBS            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                  REDUCAOBC    VARCHAR2(3)                                           Redução BC            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS           CREDITOPRESUMIDO    VARCHAR2(3)                                    Credito Presumido            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS           ESTORNODECREDITO    VARCHAR2(3)                                   Estorno de Credito            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS             TIPODEALIQUOTA   VARCHAR2(25)                                     Tipo de Alíquota            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                        NFE    VARCHAR2(3)                               Nota fiscal eletrônica            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                       NFCE    VARCHAR2(3)                                  NF Cupom eletrônico            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                        CTE    VARCHAR2(3)                                        CT eletrônico            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                      CTEOS    VARCHAR2(3)                                    CTe Ordem Serviço            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                        BPE    VARCHAR2(3)                                        Documento BPe            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                       NF3E    VARCHAR2(3)                                       Documento NF3e            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                      NFCOM    VARCHAR2(3)                                      Documento NFCom            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                       NFSE    VARCHAR2(3)                                       Documento NFSE            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                      BPETM    VARCHAR2(3)                                      Documento BPeTM            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                      BPETA    VARCHAR2(3)                                      Documento BPeTA            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                       NFAG    VARCHAR2(3)                                       Documento NFAg            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                     NFSVIA    VARCHAR2(3)                                     Documento NFSVIA            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                      NFABI    VARCHAR2(3)                                      Documento NFABI            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                      NFGAS    VARCHAR2(3)                                      Documento NFGas            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                       DERE    VARCHAR2(3)                                       Documento DERE            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS              NUMERODOANEXO    VARCHAR2(5)                                      Numero do Anexo            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS            URLDALEGISLACAO  VARCHAR2(100)                                    Url da Legislação            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                         UF    VARCHAR2(2)                                     Unidade Federada    CHAVE PRIMÁRIA (PK)                        —
PCCSTTRIBUTACAOIBSCBS          TRIBUTACAOGIBSCBS    VARCHAR2(3)                                   Gera grupo IBS CBS            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS             TRIBMONONORMAL    VARCHAR2(3)                         Tributação Monofásica Normal            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS              TRIBMONORETEN    VARCHAR2(3)             Tributação Monofásica sujeita a retenção            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS             TRIBMONORETANT    VARCHAR2(3)           Tributação Monofásica retida anteriormente            OPERACIONAL                        —
PCCSTTRIBUTACAOIBSCBS                TRIBMONODIF    VARCHAR2(3) Tributação Monofásica de Combustível com diferimento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*