# 📊 Tabela: PCOPCRECURSO

### Estrutura de Colunas e Restrições

      Tabela         Coluna Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCOPCRECURSO          NUMOP  NUMBER(8,0)           Número da Ordem de Produção.    CHAVE PRIMÁRIA (PK)                        —
PCOPCRECURSO      IDRECURSO NUMBER(10,0)  Código do Recurso utilizado na etapa.    CHAVE PRIMÁRIA (PK)                        —
PCOPCRECURSO       CODETAPA  NUMBER(6,0) Código da etapa utilizada na produção.    CHAVE PRIMÁRIA (PK)                        —
PCOPCRECURSO      CODFILIAL  VARCHAR2(2)          Código da filial da produção.    CHAVE PRIMÁRIA (PK)                        —
PCOPCRECURSO     QTPREVISTA NUMBER(18,6)       Quantidade de Recursos Prevista.            OPERACIONAL                        —
PCOPCRECURSO    QTREALIZADA NUMBER(18,6)     Quantidade de Recursos Realizados.            OPERACIONAL                        —
PCOPCRECURSO  CUSTOPREVISTO NUMBER(18,6)          Custo dos recursos Previstos.            OPERACIONAL                        —
PCOPCRECURSO CUSTOREALIZADO NUMBER(18,6)         Custo dos recursos Realizados.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*