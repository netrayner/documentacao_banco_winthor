# 📊 Tabela: PCBANDEIRASITEF

### Estrutura de Colunas e Restrições

         Tabela          Coluna  Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBANDEIRASITEF  CODIGOBANDEIRA   NUMBER(8,0)            Código da bandeira do TEF    CHAVE PRIMÁRIA (PK)                        —
PCBANDEIRASITEF        BANDEIRA  VARCHAR2(50)                     Nome da bandeira            OPERACIONAL                        —
PCBANDEIRASITEF    TIPOBANDEIRA  VARCHAR2(25) Tipo (VOUCHER, CREDITO, DEBITO, etc)    CHAVE PRIMÁRIA (PK)                        —
PCBANDEIRASITEF SUBTIPOBANDEIRA  VARCHAR2(25)                  Subtipo da bandeira            OPERACIONAL                        —
PCBANDEIRASITEF        DETALHES VARCHAR2(400)      Detalhes de uso e comportamento            OPERACIONAL                        —
PCBANDEIRASITEF           ATIVO   VARCHAR2(1)                Bandeira ativa ou não            OPERACIONAL                        —
PCBANDEIRASITEF         TIPOTEF  VARCHAR2(50)                      Tipo: S - SITEF            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*