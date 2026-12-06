# 📊 Tabela: PCLOGFATVAREJO

### Estrutura de Colunas e Restrições

        Tabela     Coluna Tipo/Tamanho  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGFATVAREJO       DATA         DATE                 Data            OPERACIONAL                        —
PCLOGFATVAREJO   NUMCAIXA  NUMBER(4,0)      Numero do caixa            OPERACIONAL                        —
PCLOGFATVAREJO       TIPO VARCHAR2(20)   Tipo de ocorrencia            OPERACIONAL                        —
PCLOGFATVAREJO    ARQUIVO         CLOB             Detalhes            OPERACIONAL                        —
PCLOGFATVAREJO   DETALHES         CLOB             Detalhes            OPERACIONAL                        —
PCLOGFATVAREJO DTEXCLUSAO         DATE     Data de exclusão            OPERACIONAL                        —
PCLOGFATVAREJO     NUMLOG NUMBER(10,0)    Numero sequencial    CHAVE PRIMÁRIA (PK)                        —
PCLOGFATVAREJO  NUMPEDECF NUMBER(10,0) NUMERO DE PEDIDO ECF            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*