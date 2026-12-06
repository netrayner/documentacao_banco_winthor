# 📊 Tabela: PCDOCARRECADACAO

### Estrutura de Colunas e Restrições

          Tabela           Coluna  Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCARRECADACAO        CODMODELO   NUMBER(2,0)               Código do modelo.            OPERACIONAL                        —
PCDOCARRECADACAO               UF   VARCHAR2(2)                 Uf beneficiada.            OPERACIONAL                        —
PCDOCARRECADACAO           NUMDOC  VARCHAR2(20)            Número do documento.            OPERACIONAL                        —
PCDOCARRECADACAO   AUTENTBANCARIA VARCHAR2(100)        Autentificação bancária.            OPERACIONAL                        —
PCDOCARRECADACAO VLTOTARRECADACAO  NUMBER(16,2)     Valor total da arrecadação.            OPERACIONAL                        —
PCDOCARRECADACAO     DTVENCIMENTO          DATE             Data do vencimento.            OPERACIONAL                        —
PCDOCARRECADACAO      DTPAGAMENTO          DATE              Data do pagamento.            OPERACIONAL                        —
PCDOCARRECADACAO           CODDOC   NUMBER(6,0)            Código do documento.    CHAVE PRIMÁRIA (PK)                        —
PCDOCARRECADACAO      NUMTRANSENT  NUMBER(10,0) Número da transação de entrada.            OPERACIONAL                        —
PCDOCARRECADACAO          CODCONT  NUMBER(10,0)                Código da conta.            OPERACIONAL                        —
PCDOCARRECADACAO      TIPOIMPGNRE   NUMBER(2,0)               Tipo Imposto GNRE            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*