# 📊 Tabela: PCDOCFORNECEDORES

### Estrutura de Colunas e Restrições

           Tabela           Coluna  Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCFORNECEDORES        CODFORNEC   NUMBER(7,0)     Código fornecedor.            OPERACIONAL                        —
PCDOCFORNECEDORES CODTIPODOCUMENTO   NUMBER(6,0) Código tipo documento.            OPERACIONAL                        —
PCDOCFORNECEDORES           COPIAS   NUMBER(6,0)                Copias.            OPERACIONAL                        —
PCDOCFORNECEDORES       DIAS_AVISO   NUMBER(4,0)         Dias de aviso.            OPERACIONAL                        —
PCDOCFORNECEDORES       OBSERVACAO VARCHAR2(100)            Observação.            OPERACIONAL                        —
PCDOCFORNECEDORES         VALIDADE          DATE              Validade.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*