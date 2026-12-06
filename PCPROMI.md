# 📊 Tabela: PCPROMI

### Estrutura de Colunas e Restrições

 Tabela            Coluna Tipo/Tamanho                                                                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPROMI            CODIGO  NUMBER(6,0)                                                                                                                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPROMI           CODPROD  NUMBER(6,0)                                                                                                                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPROMI                QT NUMBER(20,6)                                                                                                                 Descricao coluna QT    CHAVE PRIMÁRIA (PK)                        —
PCPROMI        VLVENDAMIN NUMBER(12,2)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCPROMI        VLVENDAMAX NUMBER(12,2)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCPROMI        QTMAXVENDA NUMBER(16,3)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCPROMI          QTMAXDIA NUMBER(16,3)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCPROMI       CODPROPRINC  NUMBER(6,0)                                                            Código da campanha principal. Permite agrupar varias campanhas a uma só.            OPERACIONAL                        —
PCPROMI RESTRICAOVALORMIN NUMBER(18,6)                                                                                                              Restrição valor mínimo            OPERACIONAL                        —
PCPROMI    RESTRICAOQTMIN  NUMBER(6,0)                                                                                                                  Quantidade mínima.            OPERACIONAL                        —
PCPROMI    RESTRICAOGRUPO  VARCHAR2(1)                                                                                                                 Restrição ao grupo.            OPERACIONAL                        —
PCPROMI         PRODOBRIG  VARCHAR2(1)                                                                                                                Produto Obrigatório.            OPERACIONAL                        —
PCPROMI    QTLIMITEBRINDE  NUMBER(6,2) Campo para armazenar a quantidade limite para o brinde, com o objetivo de servir como limitador adicional para término de campanhas            OPERACIONAL                        —
PCPROMI            SYNCFV  VARCHAR2(1)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCPROMI       CODAUXILIAR NUMBER(20,0)                                                                                                           Código Auxiliar Embalagem            OPERACIONAL                        —
PCPROMI        DTMXSALTER         DATE                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCPROMI         DTALTERC5 TIMESTAMP(6)                                                            Coluna de identifição de alteração para integracao com PDV Supermercados            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*