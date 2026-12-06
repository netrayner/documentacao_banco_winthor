# 📊 Tabela: PCBENSGRUPO

### Estrutura de Colunas e Restrições

     Tabela                        Coluna  Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBENSGRUPO                      CODGRUPO   NUMBER(6,0)                   Indica o código do grupo de bens.    CHAVE PRIMÁRIA (PK)                        —
PCBENSGRUPO                     DESCGRUPO  VARCHAR2(60)                Indica a descrição do grupo de bens.            OPERACIONAL                        —
PCBENSGRUPO                 CODPLANOCONTA   NUMBER(5,0)                 Indica o código do plano de contas.            OPERACIONAL                        —
PCBENSGRUPO               TAXADEPRECIACAO  NUMBER(10,2)                       Indica a taxa de depreciação.            OPERACIONAL                        —
PCBENSGRUPO                    CONTAATIVO  VARCHAR2(60)                            Indica a conta do ativo.            OPERACIONAL                        —
PCBENSGRUPO              CONTADEPRECIACAO  VARCHAR2(12)                      Indica a conta de depreciação.            OPERACIONAL                        —
PCBENSGRUPO          CONTADESPDEPRECIACAO  VARCHAR2(12)                 Indica a conta despesa depreciação.            OPERACIONAL                        —
PCBENSGRUPO                  CODHISTORICO   NUMBER(4,0)                       Indica o código do historico.            OPERACIONAL                        —
PCBENSGRUPO           CONTAATIVOCORRIGIDO  VARCHAR2(12)               Conta do ativo para o valor corrigido            OPERACIONAL                        —
PCBENSGRUPO     CONTADEPRECIACAOCORRIGIDO  VARCHAR2(12)           Conta depereciação para o valor corrigido            OPERACIONAL                        —
PCBENSGRUPO CONTADESPDEPRECIACAOCORRIGIDO  VARCHAR2(12) Conta despesa de depreciação para o valor corrigido            OPERACIONAL                        —
PCBENSGRUPO         CODHISTORICOCORRIGIDO   NUMBER(4,0)          Código do histórico para o valor corrigido            OPERACIONAL                        —
PCBENSGRUPO           CONTAATIVOATRIBUIDO  VARCHAR2(12)               Conta do ativo para o valor atribuido            OPERACIONAL                        —
PCBENSGRUPO     CONTADEPRECIACAOATRIBUIDO  VARCHAR2(12)            Conta depreciação para o valor atribuido            OPERACIONAL                        —
PCBENSGRUPO CONTADESPDEPRECIACAOATRIBUIDO  VARCHAR2(12) Conta despesa de depreciação para o valor atribuido            OPERACIONAL                        —
PCBENSGRUPO         CODHISTORICOATRIBUIDO   NUMBER(4,0)          Código do histórico para o valor atribuido            OPERACIONAL                        —
PCBENSGRUPO            TIPOCONTABILIZACAO   VARCHAR2(1)                   Tipo de valor para contabilização            OPERACIONAL                        —
PCBENSGRUPO         FORMULAVALORCORRIGIDO VARCHAR2(500)                          Formula do valor corrigido            OPERACIONAL                        —
PCBENSGRUPO         FORMULAVALORATRIBUIDO VARCHAR2(500)                          Formula do valor atribuido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*