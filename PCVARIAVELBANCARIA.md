# 📊 Tabela: PCVARIAVELBANCARIA

### Estrutura de Colunas e Restrições

            Tabela       Coluna  Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVARIAVELBANCARIA       CODIGO  NUMBER(10,0)     Codigo da variavel    CHAVE PRIMÁRIA (PK)                        —
PCVARIAVELBANCARIA         NOME VARCHAR2(100)       Nome da variavel            OPERACIONAL                        —
PCVARIAVELBANCARIA    DESCRICAO VARCHAR2(255)  Descrição da variavel            OPERACIONAL                        —
PCVARIAVELBANCARIA TIPOVARIAVEL  VARCHAR2(15)       Tipo da variavel            OPERACIONAL                        —
PCVARIAVELBANCARIA    TIPODADOS  VARCHAR2(15)          Tipo De dados            OPERACIONAL                        —
PCVARIAVELBANCARIA TIPOCONTEUDO  VARCHAR2(15)       Tipo de conteudo            OPERACIONAL                        —
PCVARIAVELBANCARIA       STATUS  VARCHAR2(15)        Status variavel            OPERACIONAL                        —
PCVARIAVELBANCARIA   FINALIDADE  VARCHAR2(20) finalidade da variavel            OPERACIONAL                        —
PCVARIAVELBANCARIA     PROCESSO  VARCHAR2(30)   processo da variavel            OPERACIONAL                        —
PCVARIAVELBANCARIA     CONTEUDO          CLOB   Conteudo da variavel            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*