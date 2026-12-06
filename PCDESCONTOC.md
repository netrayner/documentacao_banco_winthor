# 📊 Tabela: PCDESCONTOC

### Estrutura de Colunas e Restrições

     Tabela              Coluna  Tipo/Tamanho                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDESCONTOC              CODIGO  NUMBER(10,0)                                                       Indica o código da campanha de desconto.    CHAVE PRIMÁRIA (PK)                        —
PCDESCONTOC           DESCRICAO  VARCHAR2(40)                                                    Indica a descrição da campanha de desconto.            OPERACIONAL                        —
PCDESCONTOC            DTINICIO          DATE                                   Indica a data de início de vigência da campanha de desconto.            OPERACIONAL                        —
PCDESCONTOC               DTFIM          DATE                            Indica a data final Data final de vigência da campanha de desconto.            OPERACIONAL                        —
PCDESCONTOC      TIPOPATROCINIO   VARCHAR2(1)                                                       Indica o tipo de patrocínio da campanha.            OPERACIONAL                        —
PCDESCONTOC        TIPOCAMPANHA   VARCHAR2(3)                                                                     Indica o tipo de campanha.            OPERACIONAL                        —
PCDESCONTOC        TIPODESCONTO   VARCHAR2(1)                                                                     Indica o tipo de desconto.            OPERACIONAL                        —
PCDESCONTOC UTILIZACODPRODPRINC   VARCHAR2(1)                                                      Indica se considera famílias de produtos.            OPERACIONAL                        —
PCDESCONTOC  UTILIZACODCLIPRINC   VARCHAR2(1)                                                         Indica se considera redes de clientes.            OPERACIONAL                        —
PCDESCONTOC         METODOLOGIA VARCHAR2(400)                                                              Indica o metodologia da campamha.            OPERACIONAL                        —
PCDESCONTOC              SYNCFV   VARCHAR2(1)                                                                                            Sem descrição            OPERACIONAL                        —
PCDESCONTOC       NAODEBITCCRCA   VARCHAR2(1)             Indica se conceder a política de desconto não irá debitar do conta corrente do RCA            OPERACIONAL                        —
PCDESCONTOC     CREDITAPOLITICA   VARCHAR2(2) Indica se irá creditar no conta corrente do RCA o valor da diferença do desconto não concedido            OPERACIONAL                        —
PCDESCONTOC       COMBOCONTINUO   VARCHAR2(2)                         Identificador se a campanha de desconto faz parte do processo de combo            OPERACIONAL                        —
PCDESCONTOC           CODFILIAL   VARCHAR2(2)                                                     Código da Filial para Cadastro da Campanha            OPERACIONAL                        —
PCDESCONTOC      ALTERARPTABELA   VARCHAR2(1)                                                            Define se campanha altera o PTABELA            OPERACIONAL                        —
PCDESCONTOC          PERCFORNEC  NUMBER(10,4)                                                            Percentual custeado pelo fornecedor            OPERACIONAL                        —
PCDESCONTOC            NUMVERBA   NUMBER(8,0)                                                             Nr. da verba atribuída a campanha.            OPERACIONAL                        —
PCDESCONTOC      PERCCUSTFORNEC  NUMBER(12,4)                                                           Percentual custeado pelo fornecedor.            OPERACIONAL                        —
PCDESCONTOC          DTMXSALTER          DATE                                                                                            Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*