# 📊 Tabela: PCDOCIMP

### Estrutura de Colunas e Restrições

  Tabela    Coluna Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCIMP    CODIGO  NUMBER(6,0) Código sequencial de documento ou modalidade    CHAVE PRIMÁRIA (PK)                        —
PCDOCIMP DESCRICAO VARCHAR2(80)         Descrição do documento ou modalidade            OPERACIONAL                        —
PCDOCIMP    PADRAO  VARCHAR2(1)              Define se é um documento padrão            OPERACIONAL                        —
PCDOCIMP   TIPODOC  VARCHAR2(1)          Define o tipo do documento: [D e M]            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*