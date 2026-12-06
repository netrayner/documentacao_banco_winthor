# 📊 Tabela: PCEQUIPAMENTO

### Estrutura de Colunas e Restrições

       Tabela           Coluna Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEQUIPAMENTO   CODEQUIPAMENTO NUMBER(10,0)                                              Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCEQUIPAMENTO        CODFILIAL  VARCHAR2(2)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO          CODPROD  NUMBER(6,0)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO      NUMTRANSENT NUMBER(10,0)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO    NUMTRANSVENDA NUMBER(10,0)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO     IDPATRIMONIO VARCHAR2(75)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO     DTFABRICACAO         DATE                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO       DTEXCLUSAO         DATE                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO         VOLTAGEM VARCHAR2(20)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO         VIDAUTIL  NUMBER(6,0)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO FATORDEPRECIACAO NUMBER(18,6)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO             OBS1 VARCHAR2(75)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO             OBS2 VARCHAR2(75)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO             OBS3 VARCHAR2(75)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO  CODFUNCEXCLUSAO  NUMBER(8,0)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO CODFUNCALTERACAO  NUMBER(8,0)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO  CODFUNCINCLUSAO  NUMBER(8,0)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO       DTINCLUSAO         DATE                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO      DTDEVOLUCAO         DATE                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO      DTALTERACAO         DATE                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO            MARCA VARCHAR2(40)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO           MODELO VARCHAR2(40)                                              Sem descrição            OPERACIONAL                        —
PCEQUIPAMENTO     DTVENCIMENTO         DATE                  Data de vencimento do comodato.            OPERACIONAL                        —
PCEQUIPAMENTO         SITUACAO  VARCHAR2(1)          Indica a situação atual do equipamento.            OPERACIONAL                        —
PCEQUIPAMENTO      VLAQUISICAO NUMBER(18,6)      Valor unitário da aquisição do equipamento.            OPERACIONAL                        —
PCEQUIPAMENTO      DTAQUISICAO         DATE                Data da aquisição do equipamento.            OPERACIONAL                        —
PCEQUIPAMENTO       STATUS_DMS  VARCHAR2(5)                            Status DMS - Unilever            OPERACIONAL                        —
PCEQUIPAMENTO    CODLOCCLI_DMS  VARCHAR2(5) Código de Localização da conservadora no cliente            OPERACIONAL                        —
PCEQUIPAMENTO        CODMODELO VARCHAR2(20)                  Código do modelo do equipamento            OPERACIONAL                        —
PCEQUIPAMENTO          PROPRIO  VARCHAR2(1)                            Equipamento proprio ?            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*