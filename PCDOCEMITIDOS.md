# 📊 Tabela: PCDOCEMITIDOS

### Estrutura de Colunas e Restrições

       Tabela          Coluna Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCEMITIDOS       CODFILIAL  VARCHAR2(2)                             Código da filial.            OPERACIONAL                        —
PCDOCEMITIDOS        NUMCAIXA  NUMBER(4,0)                              Número do caixa.            OPERACIONAL                        —
PCDOCEMITIDOS  NUMCAIXAFISCAL  NUMBER(4,0)            Número do emissor de cupom fiscal.            OPERACIONAL                        —
PCDOCEMITIDOS   NUMSERIEEQUIP VARCHAR2(20)               Número de série do equipamento.            OPERACIONAL                        —
PCDOCEMITIDOS            DATA         DATE                              Data de emissão.            OPERACIONAL                        —
PCDOCEMITIDOS     MFADICIONAL  VARCHAR2(1)             Letra indicativa de MF adicional.            OPERACIONAL                        —
PCDOCEMITIDOS       MODELOECF VARCHAR2(20)            Modelo do emissor de cupom fiscal.            OPERACIONAL                        —
PCDOCEMITIDOS   NUMEROUSUARIO  NUMBER(4,0)            Número do usuário do cupom fiscal.            OPERACIONAL                        —
PCDOCEMITIDOS             COO  NUMBER(6,0)       Contador de ordem de operação do cupom.            OPERACIONAL                        —
PCDOCEMITIDOS             GNF  NUMBER(6,0)        Contador geral de operação não fiscal.            OPERACIONAL                        —
PCDOCEMITIDOS             GRG  NUMBER(6,0)        Contador geral de relatório gerencial.            OPERACIONAL                        —
PCDOCEMITIDOS             CDC  NUMBER(6,0) Ccontador de comprovante de débito e crédito.            OPERACIONAL                        —
PCDOCEMITIDOS     DENOMINACAO  VARCHAR2(2)              Símbolo referente ao doc.fiscal.            OPERACIONAL                        —
PCDOCEMITIDOS            HORA  VARCHAR2(6)                        Hora final de emissão.            OPERACIONAL                        —
PCDOCEMITIDOS        EXPORTOU  VARCHAR2(1)                                    Exportado.            OPERACIONAL                        —
PCDOCEMITIDOS      ROTINALANC VARCHAR2(48)                ROTINA QUE GRAVOU A INFORMACAO            OPERACIONAL                        —
PCDOCEMITIDOS DATAHORAEMISSAO         DATE           Data e hora de emissão de documento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*