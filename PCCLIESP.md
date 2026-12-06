# 📊 Tabela: PCCLIESP

### Estrutura de Colunas e Restrições

  Tabela        Coluna Tipo/Tamanho                                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCLIESP   TIPOCONTRAT  VARCHAR2(1)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP  TIPOCONTRATO  VARCHAR2(2)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP    VLCONTRATO NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP    VLPROPOSTO NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP      VLMINIMO NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP        VLBASE NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP       DIAVENC  NUMBER(2,0)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP     CODFILIAL  VARCHAR2(2)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP        STATUS  VARCHAR2(1)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP       MESVENC  VARCHAR2(3)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP    NUMFILIAIS  NUMBER(2,0)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP   NUMUSUARIOS  NUMBER(4,0)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP CHAVEATIVACAO VARCHAR2(40)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP     USUARIOBD VARCHAR2(40)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP        NOMEBD VARCHAR2(40)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP       SENHABD VARCHAR2(40)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP   TXVENDORCLI NUMBER(14,6)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP        CODCLI  NUMBER(6,0)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP   LOCALIZACAO  VARCHAR2(2)                                                                        Sem descrição            OPERACIONAL                        —
PCCLIESP        DTCNPJ         DATE                              Data de expiração do CNPJ não registros na PC            OPERACIONAL                        —
PCCLIESP PERIODICIDADE  NUMBER(6,0) Periodicidade que será feito a atualização dos dados da licença no cliente            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*