# 📊 Tabela: PCSNGPCTRANSCAB

### Estrutura de Colunas e Restrições

         Tabela         Coluna  Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSNGPCTRANSCAB       NUMTRANS  NUMBER(12,0)                           Número da Transação    CHAVE PRIMÁRIA (PK)                        —
PCSNGPCTRANSCAB      CODFILIAL   VARCHAR2(2)                              Código da Filial            OPERACIONAL                        —
PCSNGPCTRANSCAB          DTMOV          DATE                             Data do Movimento            OPERACIONAL                        —
PCSNGPCTRANSCAB      TIPOTRANS   VARCHAR2(1)                             Tipo de Transação            OPERACIONAL                        —
PCSNGPCTRANSCAB  CODTIPORECEIT   NUMBER(1,0)                 Código do Tipo de Receituário            OPERACIONAL                        —
PCSNGPCTRANSCAB    NUMNOTIFMED  VARCHAR2(10)          Número da Notificação de Medicamento            OPERACIONAL                        —
PCSNGPCTRANSCAB   DTPRESCRICAO          DATE                            Data da Prescrição            OPERACIONAL                        —
PCSNGPCTRANSCAB   NOMEPRESCRIT VARCHAR2(100)                               Nome Prescritor            OPERACIONAL                        —
PCSNGPCTRANSCAB   TIPOCONSPROF   VARCHAR2(6)           Conselho Profissional do Prescritor            OPERACIONAL                        —
PCSNGPCTRANSCAB     NUMREGPROF  VARCHAR2(30) Número do Registro Profissional do Prescritor            OPERACIONAL                        —
PCSNGPCTRANSCAB     UFCONSPROF   VARCHAR2(2)           UF Conselho Profissional Prescritor            OPERACIONAL                        —
PCSNGPCTRANSCAB  CODTIPOUSOMED   NUMBER(1,0)                Código Tipo de Uso Medicamento            OPERACIONAL                        —
PCSNGPCTRANSCAB      NOMECOMPR VARCHAR2(100)                                Nome Comprador            OPERACIONAL                        —
PCSNGPCTRANSCAB   CODTIPODOCUM   NUMBER(2,0)      Código do Tipo de Documento do Comprador            OPERACIONAL                        —
PCSNGPCTRANSCAB   TIPOORGAOEXP   VARCHAR2(8)     Orgão Expedidor do Documento do Comprador            OPERACIONAL                        —
PCSNGPCTRANSCAB       NUMDOCUM  VARCHAR2(30)              Número do Documento do Comprador            OPERACIONAL                        —
PCSNGPCTRANSCAB        UFDOCUM   VARCHAR2(2)          UF Emissão do Documento do Comprador            OPERACIONAL                        —
PCSNGPCTRANSCAB      MATRICULA   NUMBER(8,0)                          Matricula do usuário            OPERACIONAL                        —
PCSNGPCTRANSCAB       DTULTALT          DATE                      Data da Última Alteração            OPERACIONAL                        —
PCSNGPCTRANSCAB  CODTIPOPERFIS   NUMBER(2,0)             Código do Tipo de Operação Fiscal            OPERACIONAL                        —
PCSNGPCTRANSCAB        NUMNOTA   NUMBER(9,0)                         Número da Nota Fiscal            OPERACIONAL                        —
PCSNGPCTRANSCAB        DTEMISS          DATE                Data de Emissão da Nota Fiscal            OPERACIONAL                        —
PCSNGPCTRANSCAB          SERIE   VARCHAR2(3)                                         Série            OPERACIONAL                        —
PCSNGPCTRANSCAB    CODEMITENTE   NUMBER(6,0)                            Código do Emitente            OPERACIONAL                        —
PCSNGPCTRANSCAB CODTIPMOTPERDA   NUMBER(2,0)             Código do Tipo de Motivo de Perda            OPERACIONAL                        —
PCSNGPCTRANSCAB         SEQEXP  NUMBER(10,0)                       Sequência de Exportação            OPERACIONAL                        —
PCSNGPCTRANSCAB       CPFCOMPR  VARCHAR2(14)                              CPF do Comprador            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*