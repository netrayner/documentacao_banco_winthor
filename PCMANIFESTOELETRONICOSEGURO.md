# 📊 Tabela: PCMANIFESTOELETRONICOSEGURO

### Estrutura de Colunas e Restrições

                     Tabela            Coluna Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMANIFESTOELETRONICOSEGURO      NUMTRANSACAO NUMBER(10,0)                 Transação do MDFe que vinculado a este seguro            OPERACIONAL                        —
PCMANIFESTOELETRONICOSEGURO    NOMESEGURADORA VARCHAR2(30)                          Nome da seguradora vinculada ao MDFe            OPERACIONAL                        —
PCMANIFESTOELETRONICOSEGURO    CNPJSEGURADORA VARCHAR2(14)                            CNPJ da segurador vinculada o MDFe            OPERACIONAL                        —
PCMANIFESTOELETRONICOSEGURO RESPONSAVELSEGURO  NUMBER(1,0) 1 - Emitente do MDFe 2 - Contratante do serviço de transporte            OPERACIONAL                        —
PCMANIFESTOELETRONICOSEGURO    CNPJRESPSEGURO VARCHAR2(14)                       CNPJ do responsável pelo seguro do MDFe            OPERACIONAL                        —
PCMANIFESTOELETRONICOSEGURO      NUMAVERBACAO VARCHAR2(40)                      Número de averbação do seguro contratado            OPERACIONAL                        —
PCMANIFESTOELETRONICOSEGURO        NUMAPOLICE VARCHAR2(20)                          Número da apolice do seguro contrato            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*