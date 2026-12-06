# 📊 Tabela: PCLAUDOC

### Estrutura de Colunas e Restrições

  Tabela          Coluna Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLAUDOC         IDLAUDO  NUMBER(8,0)     Identificação do Laudo.    CHAVE PRIMÁRIA (PK)                        —
PCLAUDOC         CODPROD  NUMBER(8,0)         Código do Produto.             OPERACIONAL                        —
PCLAUDOC DESCRICAOPADRAO VARCHAR2(40)      Descrição da análise.             OPERACIONAL                        —
PCLAUDOC     VALORPADRAO VARCHAR2(40)   Valor padrão da análise.             OPERACIONAL                        —
PCLAUDOC          VERSAO  NUMBER(8,0) Versão das especificações.             OPERACIONAL                        —
PCLAUDOC          DTLANC         DATE Data de cadastro do laudo.             OPERACIONAL                        —
PCLAUDOC     CODFUNCLANC  NUMBER(8,0)   Funcionário responsável.             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*