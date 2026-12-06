# 📊 Tabela: PCAPURACAOICMS

### Estrutura de Colunas e Restrições

        Tabela     Coluna  Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAPURACAOICMS      LIVRO   VARCHAR2(4) Tipo de livro selecionado para impressão.    CHAVE PRIMÁRIA (PK)                        —
PCAPURACAOICMS  CODFILIAL   VARCHAR2(2)                Código da filial apuração.    CHAVE PRIMÁRIA (PK)                        —
PCAPURACAOICMS        MES   NUMBER(2,0)                          Mês de apuração.    CHAVE PRIMÁRIA (PK)                        —
PCAPURACAOICMS        ANO   NUMBER(4,0)                          Ano de apuração.    CHAVE PRIMÁRIA (PK)                        —
PCAPURACAOICMS  NOMECAMPO  VARCHAR2(20)                     Nome do campo setado.    CHAVE PRIMÁRIA (PK)                        —
PCAPURACAOICMS VALORCAMPO VARCHAR2(200)                    Valor do campo setado.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*