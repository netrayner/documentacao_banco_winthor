# 📊 Tabela: PCCLIENTCIASHOP

### Estrutura de Colunas e Restrições

         Tabela                    Coluna  Tipo/Tamanho                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCLIENTCIASHOP                 NUMPEDWEB  NUMBER(10,0)                                    Número do pedido Ciashop    CHAVE PRIMÁRIA (PK)                        —
PCCLIENTCIASHOP                   CLIENTE  VARCHAR2(60)                                             Nome do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                 CODFILIAL   VARCHAR2(2)                                    Código da Filial Winthor    CHAVE PRIMÁRIA (PK)                        —
PCCLIENTCIASHOP                    CGCENT  VARCHAR2(18)                                         CPF/CNPJ do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                  ENDERENT  VARCHAR2(40)                                         Endereço do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                 NUMEROENT   VARCHAR2(6)                               Número do endereço do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                 BAIRROENT  VARCHAR2(40)                                           Bairro do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                    TELENT  VARCHAR2(13)                                         Telefone do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                  MUNICENT  VARCHAR2(15)                                        Município do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                    ESTENT   VARCHAR2(2)                                               UF do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                    CEPENT   VARCHAR2(9)                                              CEP do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                     IEENT  VARCHAR2(15)                               Inscrição Estadual do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                     EMAIL VARCHAR2(100)                                            Email do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                       OBS VARCHAR2(100)                                      Observações do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP               NOMECONTATO  VARCHAR2(40)                                  Nome do contato do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP           TELEFONECONTATO  VARCHAR2(13)                              Telefone do contato do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                OBSCONTATO  VARCHAR2(75)                           Observações do contato do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                 CODCIDADE   NUMBER(6,0)                                 Código da cidade do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                        RG  VARCHAR2(20)                          Número do RG do contato do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP                    DTNASC          DATE                    Data de nascimento do contato do cliente            OPERACIONAL                        —
PCCLIENTCIASHOP IDENTIFICACAO_ESTRANGEIRO  VARCHAR2(20) Número do documento de identificação de contato estrangeiro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*