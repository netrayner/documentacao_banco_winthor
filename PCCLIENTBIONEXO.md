# 📊 Tabela: PCCLIENTBIONEXO

### Estrutura de Colunas e Restrições

         Tabela       Coluna  Tipo/Tamanho                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCLIENTBIONEXO       CODCLI   NUMBER(6,0)                                     Código do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO      CLIENTE  VARCHAR2(60)                                  Descrição do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO     FANTASIA  VARCHAR2(40)              Descrição do nome de fantasia do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO       CGCENT  VARCHAR2(18)                                   CPF/CNPJ do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO INSCESTADUAL  VARCHAR2(20)                         Inscrição estadual do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO     EMAILNFE VARCHAR2(100)                 Email usado para envio do arquivo NFE            OPERACIONAL                        —
PCCLIENTBIONEXO       CEPCOM   VARCHAR2(9)                                        CEP do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO     ENDERCOM  VARCHAR2(40)                         Endereço comercial do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO     MUNICCOM  VARCHAR2(15)            Município do endereço comercial do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO       ESTCOM   VARCHAR2(2)   Unidade federativa do endereço comercial do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO       TELCOM  VARCHAR2(13)                         Telefone comercial do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO       FAXCOM  VARCHAR2(15)                              Fax comercial do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO       CEPENT   VARCHAR2(9)                  CEP do endereço comercial do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO     ENDERENT  VARCHAR2(40)                        Endereço de entrega do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO     MUNICENT  VARCHAR2(15)           Município do endereço de entrega do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO       ESTENT   VARCHAR2(2)  Unidade federativa do endereço de entrega do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO       TELENT  VARCHAR2(13)                        Telefone de entrega do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO       CEPCOB   VARCHAR2(9)                            CEP de cobrança do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO     ENDERCOB  VARCHAR2(40)                       Endereço de cobrança do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO     MUNICCOB  VARCHAR2(15)                      Munícipio de cobrança do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO       ESTCOB   VARCHAR2(2) Unidade federativa do endereço de cobrança do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO       TELCOB  VARCHAR2(13)                       Telefone de cobrança do cliente            OPERACIONAL                        —
PCCLIENTBIONEXO     CODPRACA   NUMBER(6,0)                  Código da praça vinculada ao cliente            OPERACIONAL                        —
PCCLIENTBIONEXO   DTCADASTRO          DATE                                      Data de cadastro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*