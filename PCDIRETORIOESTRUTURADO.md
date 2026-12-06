# 📊 Tabela: PCDIRETORIOESTRUTURADO

### Estrutura de Colunas e Restrições

                Tabela                     Coluna Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDIRETORIOESTRUTURADO          FILIALSELECIONADO  VARCHAR2(1)                       Filial Selecionado            OPERACIONAL                        —
PCDIRETORIOESTRUTURADO   ANOMESDIAYYYYSELECIONADO  VARCHAR2(1)                         Data Selecionado            OPERACIONAL                        —
PCDIRETORIOESTRUTURADO   ANOMESDIAAAAASELECIONADO  VARCHAR2(1)                         Data Selecionado            OPERACIONAL                        —
PCDIRETORIOESTRUTURADO            TIPOSELECIONADO  VARCHAR2(1)                         Tipo Selecionado            OPERACIONAL                        —
PCDIRETORIOESTRUTURADO NUMCARREGAMENTOSELECIONADO  VARCHAR2(1)       Número do Carregamento Selecionado            OPERACIONAL                        —
PCDIRETORIOESTRUTURADO     FILIALSELECIONADOORDEM  NUMBER(1,0)                 Ordem Filial Selecionado            OPERACIONAL                        —
PCDIRETORIOESTRUTURADO         ANOMESDIAYYYYORDEM  NUMBER(1,0)                  Orderm Data Selecionado            OPERACIONAL                        —
PCDIRETORIOESTRUTURADO         ANOMESDIAAAAAORDEM  NUMBER(1,0)                  Orderm Data Selecionado            OPERACIONAL                        —
PCDIRETORIOESTRUTURADO                  TIPOORDEM  NUMBER(1,0)                   Ordem Tipo Selecionado            OPERACIONAL                        —
PCDIRETORIOESTRUTURADO       NUMCARREGAMENTOORDEM  NUMBER(1,0) Ordem Número de Carregamento Selecionado            OPERACIONAL                        —
PCDIRETORIOESTRUTURADO  DIRESTRUTURADOSELECIONADO  VARCHAR2(1)        Diretorio estruturado Selecionado            OPERACIONAL                        —
PCDIRETORIOESTRUTURADO                     CODIGO NUMBER(10,0)                                   Código    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*