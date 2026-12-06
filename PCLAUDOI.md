# 📊 Tabela: PCLAUDOI

### Estrutura de Colunas e Restrições

  Tabela           Coluna Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLAUDOI          IDLAUDO  NUMBER(8,0)                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLAUDOI          CODPROD  NUMBER(8,0)          Código do Produto.            OPERACIONAL                        —
PCLAUDOI  DESCRICAOPADRAO VARCHAR2(40)      Descrição da análise.             OPERACIONAL                        —
PCLAUDOI      VALORPADRAO VARCHAR2(40)   Valor padrão da análise.             OPERACIONAL                        —
PCLAUDOI           VERSAO  NUMBER(8,0) Versão das especificações.             OPERACIONAL                        —
PCLAUDOI           DTLANC         DATE Data de cadastro do laudo.             OPERACIONAL                        —
PCLAUDOI      CODFUNCLANC  NUMBER(8,0)   Funcionário responsável.             OPERACIONAL                        —
PCLAUDOI        CODFILIAL  VARCHAR2(2)  Código da Filial do lote.             OPERACIONAL                        —
PCLAUDOI          NUMLOTE VARCHAR2(15) Número do lote do produto.             OPERACIONAL                        —
PCLAUDOI RESULTADOANALISE VARCHAR2(40)   Valor padrão da análise.             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*