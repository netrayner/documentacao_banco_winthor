# 📊 Tabela: PCDOCEMITIDOSECF

### Estrutura de Colunas e Restrições

          Tabela          Coluna  Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCEMITIDOSECF     NUMSERIEECF  VARCHAR2(20)              Número de Série do ECF    CHAVE PRIMÁRIA (PK)                        —
PCDOCEMITIDOSECF       CODFILIAL   VARCHAR2(2)                    Código da Filial            OPERACIONAL                        —
PCDOCEMITIDOSECF        NUMCAIXA   NUMBER(3,0)                     Número do Caixa            OPERACIONAL                        —
PCDOCEMITIDOSECF           VALOR  NUMBER(14,2)                Valor do comprovante            OPERACIONAL                        —
PCDOCEMITIDOSECF             COO  NUMBER(10,0)                   Contador de ordem    CHAVE PRIMÁRIA (PK)                        —
PCDOCEMITIDOSECF             GNF  NUMBER(10,0)        Geral de operação não fiscal            OPERACIONAL                        —
PCDOCEMITIDOSECF             GRG  NUMBER(10,0)        Geral de relatório gerencial            OPERACIONAL                        —
PCDOCEMITIDOSECF             CDC  NUMBER(10,0)     Comprovante de débito e crédito            OPERACIONAL                        —
PCDOCEMITIDOSECF     DENOMINICAO   VARCHAR2(2)                 Tipo do Comprovante            OPERACIONAL                        —
PCDOCEMITIDOSECF            HORA   VARCHAR2(8)                 Hora do Comprovante            OPERACIONAL                        —
PCDOCEMITIDOSECF       EXPORTADO   VARCHAR2(1)            Exportação para Servidor            OPERACIONAL                        —
PCDOCEMITIDOSECF    DTEXPORTACAO          DATE  Data de Exportação para o Servidor            OPERACIONAL                        —
PCDOCEMITIDOSECF      ASSINATURA VARCHAR2(255)                        Código MD-5.            OPERACIONAL                        —
PCDOCEMITIDOSECF         TIPODOC   VARCHAR2(2)           Tipo do documento emitido            OPERACIONAL                        —
PCDOCEMITIDOSECF        ALTERADO   VARCHAR2(1)              Indica se foi alterado            OPERACIONAL                        —
PCDOCEMITIDOSECF     COOORIGINAL  NUMBER(10,0)              Número do COO original            OPERACIONAL                        —
PCDOCEMITIDOSECF      DATASTRING  VARCHAR2(20)                         Data string            OPERACIONAL                        —
PCDOCEMITIDOSECF          MD5PAF VARCHAR2(200)   Assinatura MD5 do registro do PAF            OPERACIONAL                        —
PCDOCEMITIDOSECF   NUMUSUARIOECF   NUMBER(4,0)   Indica o numero do usuario da ECF            OPERACIONAL                        —
PCDOCEMITIDOSECF            DATA          DATE              Data emissão documento            OPERACIONAL                        —
PCDOCEMITIDOSECF DATAHORAEMISSAO          DATE Data e hora de emissão de documento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*