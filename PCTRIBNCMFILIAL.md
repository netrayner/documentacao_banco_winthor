# 📊 Tabela: PCTRIBNCMFILIAL

### Estrutura de Colunas e Restrições

         Tabela                   Coluna Tipo/Tamanho                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTRIBNCMFILIAL                CODFILIAL  VARCHAR2(2)                                                     CODIGO FILIAL    CHAVE PRIMÁRIA (PK)                        —
PCTRIBNCMFILIAL                   CODNCM VARCHAR2(20)                                                        CODIGO NCM    CHAVE PRIMÁRIA (PK)                        —
PCTRIBNCMFILIAL            PERCENTFISICA  NUMBER(7,4)                                          PERCENTUAL PESSOA FISICA            OPERACIONAL                        —
PCTRIBNCMFILIAL          PERCENTJURIDICA  NUMBER(7,4)                                        PERCENTUAL PESSOA JURIDICA            OPERACIONAL                        —
PCTRIBNCMFILIAL   PERCENTFISICAIMPORTADO  NUMBER(7,4)                       % de Pessoa Física para produtos Importados            OPERACIONAL                        —
PCTRIBNCMFILIAL PERCENTJURIDICAIMPORTADO  NUMBER(7,4)                     % de Pessoa Juridica para produtos importados            OPERACIONAL                        —
PCTRIBNCMFILIAL       PERCFISICAMUNICNAC  NUMBER(7,4)    % tributos municipais de produtos nacionais para pessoa fisica            OPERACIONAL                        —
PCTRIBNCMFILIAL         PERCFISICAESTNAC  NUMBER(7,4)     % tributos estaduais de produtos nacionais para pessoa fisica            OPERACIONAL                        —
PCTRIBNCMFILIAL      PERCJURIDICMUNICNAC  NUMBER(7,4)  % tributos municipais de produtos nacionais para pessoa juridica            OPERACIONAL                        —
PCTRIBNCMFILIAL        PERCJURIDICESTNAC  NUMBER(7,4)   % tributos estaduais de produtos nacionais para pessoa juridica            OPERACIONAL                        —
PCTRIBNCMFILIAL       PERCFISICAMUNICIMP  NUMBER(7,4)   % tributos municipais de produtos importados para pessoa física            OPERACIONAL                        —
PCTRIBNCMFILIAL         PERCFISICAESTIMP  NUMBER(7,4)    % tributos estaduais de produtos importados para pessoa física            OPERACIONAL                        —
PCTRIBNCMFILIAL      PERCJURIDICMUNICIMP  NUMBER(7,4) % tributos municipais de produtos importados para pessoa juridica            OPERACIONAL                        —
PCTRIBNCMFILIAL        PERCJURIDICESTIMP  NUMBER(7,4) % tributos municipais de produtos importados para pessoa juridica            OPERACIONAL                        —
PCTRIBNCMFILIAL                    CODEX  NUMBER(2,0)                                 Indica o código da exceção do NCM            OPERACIONAL                        —
PCTRIBNCMFILIAL      DATAULTIMAALTERACAO         DATE                                        Data de Ultima Atualização            OPERACIONAL                        —
PCTRIBNCMFILIAL                DTALTERC5 TIMESTAMP(6)                                                 Data de alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*