# 📊 Tabela: PCCLIENTDELIVERY

### Estrutura de Colunas e Restrições

          Tabela                    Coluna  Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCLIENTDELIVERY            CODCLIDELIVERY   NUMBER(6,0)                             Código do cliente    CHAVE PRIMÁRIA (PK)                        —
PCCLIENTDELIVERY                   CLIENTE  VARCHAR2(60)                               Nome do cliente            OPERACIONAL                        —
PCCLIENTDELIVERY                    CGCENT  VARCHAR2(18)                                      CPF/CNPJ            OPERACIONAL                        —
PCCLIENTDELIVERY                  ENDERENT  VARCHAR2(40)                                      Endereço            OPERACIONAL                        —
PCCLIENTDELIVERY                 NUMEROENT   VARCHAR2(6)                            Número do endereço            OPERACIONAL                        —
PCCLIENTDELIVERY                 BAIRROENT  VARCHAR2(40)                                        Bairro            OPERACIONAL                        —
PCCLIENTDELIVERY                    TELENT  VARCHAR2(15)                                      Telefone            OPERACIONAL                        —
PCCLIENTDELIVERY                 CODCIDADE   NUMBER(6,0)                                 Código cidade            OPERACIONAL                        —
PCCLIENTDELIVERY                  MUNICENT  VARCHAR2(15)                                     Municipio            OPERACIONAL                        —
PCCLIENTDELIVERY                    ESTENT   VARCHAR2(2)                                        Estado            OPERACIONAL                        —
PCCLIENTDELIVERY                    CEPENT   VARCHAR2(9)                                           CEP            OPERACIONAL                        —
PCCLIENTDELIVERY                     EMAIL VARCHAR2(100)                                        E-mail            OPERACIONAL                        —
PCCLIENTDELIVERY                        RG  VARCHAR2(20)                          Número da identidade            OPERACIONAL                        —
PCCLIENTDELIVERY                     IEENT  VARCHAR2(15)                            Inscrição estadual            OPERACIONAL                        —
PCCLIENTDELIVERY                       OBS VARCHAR2(100)                        Observação de cadastro            OPERACIONAL                        —
PCCLIENTDELIVERY                    DTNASC          DATE                            Data de nascimento            OPERACIONAL                        —
PCCLIENTDELIVERY               NOMECONTATO  VARCHAR2(40)                    Nome do contato do cliente            OPERACIONAL                        —
PCCLIENTDELIVERY           TELEFONECONTATO  VARCHAR2(15)                           Telefone do contato            OPERACIONAL                        —
PCCLIENTDELIVERY                OBSCONTATO  VARCHAR2(75)                         Observação do contato            OPERACIONAL                        —
PCCLIENTDELIVERY       DTEXPORTACAOSERVINT          DATE Dta de exportação para servidor intermediário            OPERACIONAL                        —
PCCLIENTDELIVERY          EXPORTADOSERVINT   VARCHAR2(1)       Exportado para o servidor intermediário            OPERACIONAL                        —
PCCLIENTDELIVERY        IMPORTADOSERVPRINC   VARCHAR2(1)             Importado para servidor principal            OPERACIONAL                        —
PCCLIENTDELIVERY     DTIMPORTACAOSERVPRINC          DATE     Dta de exportação para servidor principal            OPERACIONAL                        —
PCCLIENTDELIVERY IDENTIFICACAO_ESTRANGEIRO  VARCHAR2(20)        Identificação para cliente estrangeiro            OPERACIONAL                        —
PCCLIENTDELIVERY                DTCADASTRO          DATE                              Data de cadastro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*