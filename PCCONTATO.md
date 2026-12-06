# 📊 Tabela: PCCONTATO

### Estrutura de Colunas e Restrições

   Tabela              Coluna   Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTATO              CODCLI    NUMBER(6,0)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO         NOMECONTATO   VARCHAR2(40)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO         TIPOCONTATO    VARCHAR2(1)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO              CGCCPF   VARCHAR2(18)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO        DTNASCIMENTO           DATE                                          Sem descrição            OPERACIONAL                        —
PCCONTATO              HOBBIE   VARCHAR2(50)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO                TIME   VARCHAR2(30)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO         NOMECONJUGE   VARCHAR2(40)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO       DTNASCCONJUGE           DATE                                          Sem descrição            OPERACIONAL                        —
PCCONTATO            ENDERECO   VARCHAR2(40)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO              BAIRRO   VARCHAR2(30)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO              CIDADE   VARCHAR2(30)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO                 CEP    VARCHAR2(9)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO               CARGO   VARCHAR2(30)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO            TELEFONE   VARCHAR2(18)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO             CELULAR   VARCHAR2(18)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO               EMAIL   VARCHAR2(50)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO             AUTORCH    VARCHAR2(1)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO              ESTADO    VARCHAR2(2)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO                 DOC   VARCHAR2(20)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO          CODCONTATO    NUMBER(6,0)                                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONTATO       PARTICIPSOCIO    NUMBER(5,2)                                          Sem descrição            OPERACIONAL                        —
PCCONTATO         DTSOCIEDADE           DATE Data de entrada do socio no contrato social.            OPERACIONAL                        —
PCCONTATO                 OBS VARCHAR2(1000)             Indica a observação do contrato.            OPERACIONAL                        —
PCCONTATO           CGCCPFAUX   VARCHAR2(14)                 Indica CNPJ/CPF sem mascara.            OPERACIONAL                        —
PCCONTATO                  RG   VARCHAR2(20)      Registro geral para contato procurador.            OPERACIONAL                        —
PCCONTATO          AUTORIZADO    VARCHAR2(1)                           Contato autorizado            OPERACIONAL                        —
PCCONTATO            CODBANCO    NUMBER(4,0)                              Código do banco            OPERACIONAL                        —
PCCONTATO             AGENCIA    VARCHAR2(6)                                      Agência            OPERACIONAL                        —
PCCONTATO               CONTA   VARCHAR2(10)                               Conta corrente            OPERACIONAL                        —
PCCONTATO MOTIVONAOAUTORIZADO VARCHAR2(2000)                 Motivo de não ser autorizado            OPERACIONAL                        —
PCCONTATO          DTBLOQUEIO           DATE                             Data de bloqueio            OPERACIONAL                        —
PCCONTATO       DTDESBLOQUEIO           DATE                          Data de desbloqueio            OPERACIONAL                        —
PCCONTATO     CODFUNCBLOQUEIO    NUMBER(8,0)                 Cód. funcionário de bloqueio            OPERACIONAL                        —
PCCONTATO  CODFUNCDESBLOQUEIO    NUMBER(8,0)              Cód. funcionário de desbloqueio            OPERACIONAL                        —
PCCONTATO               SENHA   VARCHAR2(32)         Senha de login do contato do cliente            OPERACIONAL                        —
PCCONTATO          DTMXSALTER           DATE                                          Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*