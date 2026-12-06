# 📊 Tabela: PCNFENTPISCOFINS

### Estrutura de Colunas e Restrições

          Tabela                    Coluna  Tipo/Tamanho                                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFENTPISCOFINS          CODTRIBPISCOFINS   NUMBER(3,0)                                       Código situação tributária PIS/COFINS    CHAVE PRIMÁRIA (PK)                        —
PCNFENTPISCOFINS                 VLBASEPIS  NUMBER(18,6)                                                           Valor da base PIS            OPERACIONAL                        —
PCNFENTPISCOFINS              VLBASECOFINS  NUMBER(18,6)                                                        Valor da base COFINS            OPERACIONAL                        —
PCNFENTPISCOFINS                    PERPIS  NUMBER(12,4)                                                  Valor do percentual do PIS    CHAVE PRIMÁRIA (PK)                        —
PCNFENTPISCOFINS                 PERCOFINS  NUMBER(12,4)                                               Valor do percentual do COFINS    CHAVE PRIMÁRIA (PK)                        —
PCNFENTPISCOFINS                  VLCOFINS  NUMBER(18,6)                                                             Valor do Cofins            OPERACIONAL                        —
PCNFENTPISCOFINS                     VLPIS  NUMBER(18,6)                                                                Valor do Pis            OPERACIONAL                        —
PCNFENTPISCOFINS               NUMTRANSENT  NUMBER(10,0)                                                 Número transação de entrada            OPERACIONAL                        —
PCNFENTPISCOFINS                NATCREDITO   VARCHAR2(2) Natureza de Crédito de PIS/COFINS das notas fiscais de serviços adquiridos.            OPERACIONAL                        —
PCNFENTPISCOFINS         NUMTRANSPISCOFINS  NUMBER(10,0)                                          Número de transação de PIS/COFINS.    CHAVE PRIMÁRIA (PK)                        —
PCNFENTPISCOFINS                   CODCONT  NUMBER(10,0)                                                              Conta contábil            OPERACIONAL                        —
PCNFENTPISCOFINS          CODCONTACONTSPED VARCHAR2(255)                         Código da conta contábil que será utilizada no sped            OPERACIONAL                        —
PCNFENTPISCOFINS PERCREDBASEPISCOFINSFRETE  NUMBER(12,4)               Percentual de redução da base para o calculo pis/cofins Frete            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*