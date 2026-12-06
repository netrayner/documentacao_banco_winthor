# 📊 Tabela: PCCONTADOR

### Estrutura de Colunas e Restrições

    Tabela                Coluna Tipo/Tamanho                                                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTADOR           CODCONTADOR  NUMBER(5,0)                                                                                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONTADOR         NOME_CONTADOR VARCHAR2(50)                                                                                                    Sem descrição            OPERACIONAL                        —
PCCONTADOR                   CRC VARCHAR2(15)                                                                                                    Sem descrição            OPERACIONAL                        —
PCCONTADOR                    RG VARCHAR2(20)                                                                                                    Sem descrição            OPERACIONAL                        —
PCCONTADOR              ENDERECO VARCHAR2(50)                                                                                                    Sem descrição            OPERACIONAL                        —
PCCONTADOR                BAIRRO VARCHAR2(30)                                                                                                    Sem descrição            OPERACIONAL                        —
PCCONTADOR             CODCIDADE  NUMBER(6,0)                                                                                                    Sem descrição            OPERACIONAL                        —
PCCONTADOR                   CEP VARCHAR2(10)                                                                                                    Sem descrição            OPERACIONAL                        —
PCCONTADOR            TELEFONE01 VARCHAR2(13)                                                                                                    Sem descrição            OPERACIONAL                        —
PCCONTADOR            TELEFONE02 VARCHAR2(13)                                                                                                    Sem descrição            OPERACIONAL                        —
PCCONTADOR               CELULAR VARCHAR2(13)                                                                                                    Sem descrição            OPERACIONAL                        —
PCCONTADOR                 EMAIL VARCHAR2(70)                                                                                                    Sem descrição            OPERACIONAL                        —
PCCONTADOR         TIPOINSCRICAO  VARCHAR2(4)                                                                Indica o tipo de inscrição do contador.            OPERACIONAL                        —
PCCONTADOR          CNPJ_CPF_CEI VARCHAR2(15)                                                              Indica o numero da inscrição do contador.            OPERACIONAL                        —
PCCONTADOR          TIPOCONTADOR  VARCHAR2(1)                                                            Indica se e Contador ou Téc. Contabilidade.            OPERACIONAL                        —
PCCONTADOR         DTVALIDADECRC         DATE                                                                               Data de validade do CRC.            OPERACIONAL                        —
PCCONTADOR QUALIFICACAOASSINANTE  NUMBER(5,0) Qualificação do Assinante essa opção deverá apresentar a tabela de ¿Qualificação do Assinante¿ do sped            OPERACIONAL                        —
PCCONTADOR         REPRESENTANTE      CHAR(1)                                                                         Representante Legal da Empresa            OPERACIONAL                        —
PCCONTADOR          SEQUENCIACRC VARCHAR2(20)                                                                                       Sequencia do CRC            OPERACIONAL                        —
PCCONTADOR        DTVALIDADEDHPC         DATE                                                                                      Dt. Validade DHPC            OPERACIONAL                        —
PCCONTADOR                 UFCRC  VARCHAR2(2)                                                                             UF do orgão emissor do CRC            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*