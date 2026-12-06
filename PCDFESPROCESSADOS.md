# 📊 Tabela: PCDFESPROCESSADOS

### Estrutura de Colunas e Restrições

           Tabela         Coluna  Tipo/Tamanho                                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDFESPROCESSADOS           DATA          DATE                                                                         Data do processamento            OPERACIONAL                        —
PCDFESPROCESSADOS CHAVEDOCUMENTO  VARCHAR2(44)                                                                            Chave do documento            OPERACIONAL                        —
PCDFESPROCESSADOS        TIPODOC   VARCHAR2(7)                                               Tipo do documento, pode ser NFE, CTE, MDFE, CCE            OPERACIONAL                        —
PCDFESPROCESSADOS         STATUS VARCHAR2(100) Status do documento (CANCELADO, APROVADO, EM_PROCESSAMENTO, REPROVADO_LOCAL, REPROVADO_SEFAZ)            OPERACIONAL                        —
PCDFESPROCESSADOS    TIPOEMISSAO   VARCHAR2(1)                                                                     Tipo emissão do documento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*