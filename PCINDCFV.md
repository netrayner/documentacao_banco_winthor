# 📊 Tabela: PCINDCFV

### Estrutura de Colunas e Restrições

  Tabela        Coluna   Tipo/Tamanho                                                                                                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINDCFV    CODINDENIZ   NUMBER(10,0)                                                                                                                                                   Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINDCFV          DATA           DATE                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCINDCFV        CGCCLI   VARCHAR2(18)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCINDCFV     CODFILIAL    VARCHAR2(2)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCINDCFV     NUMPEDRCA   NUMBER(10,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCINDCFV   TIPOINDENIZ    VARCHAR2(1)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCINDCFV       CODUSUR    NUMBER(4,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCINDCFV           OBS   VARCHAR2(80)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCINDCFV OBSERVACAO_PC VARCHAR2(4000)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCINDCFV     IMPORTADO    NUMBER(1,0)                                                                                                                                                   Sem descrição            OPERACIONAL                        —
PCINDCFV    DTINCLUSAO           DATE                                                                                                               Grava Data e Hora da Última Importação.            OPERACIONAL                        —
PCINDCFV        CODCLI    NUMBER(6,0) Codigo do cliente que será usado em conjunto com o campo cnpj para identificar o cliente no caso de ter no cadastro mais de um cliente com mesmo cnpj            OPERACIONAL                        —
PCINDCFV   DTALTERACAO           DATE                                                                                                                         Data de Alteração no registro            OPERACIONAL                        —
PCINDCFV    NUMINDENIZ   NUMBER(10,0)                                                                                                              Número da indenização gravada na pcindc.            OPERACIONAL                        —
PCINDCFV       RETORNO    NUMBER(4,0)                                                                                                              Flag utilizado pelos fornecedores de FV.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*