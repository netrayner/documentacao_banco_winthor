# 📊 Tabela: PCDOCEMPRESAS

### Estrutura de Colunas e Restrições

       Tabela           Coluna  Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCEMPRESAS        CODFILIAL   VARCHAR2(2)         Código filial.            OPERACIONAL                        —
PCDOCEMPRESAS CODTIPODOCUMENTO   NUMBER(6,0) Código tipo documento.            OPERACIONAL                        —
PCDOCEMPRESAS           COPIAS   NUMBER(6,0)                Copias.            OPERACIONAL                        —
PCDOCEMPRESAS       DIAS_AVISO   NUMBER(4,0)            Dias Aviso.            OPERACIONAL                        —
PCDOCEMPRESAS          EMISSAO          DATE               Emissão.            OPERACIONAL                        —
PCDOCEMPRESAS       OBSERVACAO VARCHAR2(100)           Obeservação.            OPERACIONAL                        —
PCDOCEMPRESAS         VALIDADE          DATE              Validade.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*