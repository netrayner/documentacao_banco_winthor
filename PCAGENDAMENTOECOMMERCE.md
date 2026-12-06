# 📊 Tabela: PCAGENDAMENTOECOMMERCE

### Estrutura de Colunas e Restrições

                Tabela        Coluna  Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAGENDAMENTOECOMMERCE            ID  NUMBER(10,0)                     Identificador de registro    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAMENTOECOMMERCE          CRON  VARCHAR2(40) Define regra do intervalor - Função do Java            OPERACIONAL                        —
PCAGENDAMENTOECOMMERCE    TIPOAGENDA VARCHAR2(250)                           Tipo de agendamento            OPERACIONAL                        —
PCAGENDAMENTOECOMMERCE TIPOINTERVALO VARCHAR2(250)                             Tipo de intervalo            OPERACIONAL                        —
PCAGENDAMENTOECOMMERCE     INTERVALO  NUMBER(10,0)                            Valor do intervalo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*