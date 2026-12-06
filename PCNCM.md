# 📊 Tabela: PCNCM

### Estrutura de Colunas e Restrições

Tabela                    Coluna  Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
 PCNCM                    CODNCM  VARCHAR2(15)                            Código NCM.            OPERACIONAL                        —
 PCNCM                 DESCRICAO VARCHAR2(500)                         Descrição NCM.            OPERACIONAL                        —
 PCNCM                  CAPITULO   NUMBER(2,0)                          Capítulo NCM.            OPERACIONAL                        —
 PCNCM                     CODEX   NUMBER(4,0)                     Código de exceção.            OPERACIONAL                        —
 PCNCM                DTINCLUSAO          DATE                      Data da Inclusão.            OPERACIONAL                        —
 PCNCM                DTEXCLUSAO          DATE                      Data da Exclusão.            OPERACIONAL                        —
 PCNCM           CODUSURINCLUSAO   NUMBER(8,0) Código do Usuário que Cadastrou o NCM.            OPERACIONAL                        —
 PCNCM           CODUSUREXCLUSAO   NUMBER(8,0)  Código do Usuário que Inativou o NCM.            OPERACIONAL                        —
 PCNCM                  CODNCMEX  VARCHAR2(20)                 Código NCM de exceção.    CHAVE PRIMÁRIA (PK)                        —
 PCNCM                 DTALTERC5  TIMESTAMP(6)                      Data de alteração            OPERACIONAL                        —
 PCNCM OBRIGARECEITUARIOAGRICOLA   VARCHAR2(1)           Obrigar receituario agricola            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*