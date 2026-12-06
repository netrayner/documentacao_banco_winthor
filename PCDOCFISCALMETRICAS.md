# 📊 Tabela: PCDOCFISCALMETRICAS

### Estrutura de Colunas e Restrições

             Tabela         Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCFISCALMETRICAS   NUMTRANSACAO  NUMBER(37,0)        NUMTRANSACAO            OPERACIONAL                        —
PCDOCFISCALMETRICAS TIPO_DOCUMENTO  VARCHAR2(10)      TIPO_DOCUMENTO            OPERACIONAL                        —
PCDOCFISCALMETRICAS         STATUS  VARCHAR2(25)     STATUS do cstat            OPERACIONAL                        —
PCDOCFISCALMETRICAS          CSTAT   VARCHAR2(5)         CSTAT o dfe            OPERACIONAL                        —
PCDOCFISCALMETRICAS        XMOTIVO VARCHAR2(255)      XMOTIVO do dfe            OPERACIONAL                        —
PCDOCFISCALMETRICAS  CNPJ_EMITENTE  VARCHAR2(20)       CNPJ_EMITENTE            OPERACIONAL                        —
PCDOCFISCALMETRICAS             UF   VARCHAR2(2)  UF emitente do dfe            OPERACIONAL                        —
PCDOCFISCALMETRICAS       AMBIENTE   VARCHAR2(1) AMBIENTE de emissao            OPERACIONAL                        —
PCDOCFISCALMETRICAS   DATA_EMISSAO          DATE        DATA_EMISSAO            OPERACIONAL                        —
PCDOCFISCALMETRICAS     DATA_ENVIO  TIMESTAMP(6)          DATA_ENVIO            OPERACIONAL                        —
PCDOCFISCALMETRICAS   DATA_RETORNO  TIMESTAMP(6)        DATA_RETORNO            OPERACIONAL                        —
PCDOCFISCALMETRICAS    TIPOEMISSAO   NUMBER(1,0)         TIPOEMISSAO            OPERACIONAL                        —
PCDOCFISCALMETRICAS        TIPOMOV   VARCHAR2(2)       TIPOMOVIMENTO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*