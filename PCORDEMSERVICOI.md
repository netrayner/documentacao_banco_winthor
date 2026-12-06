# 📊 Tabela: PCORDEMSERVICOI

### Estrutura de Colunas e Restrições

         Tabela                    Coluna   Tipo/Tamanho                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCORDEMSERVICOI              NUMOSSERVICO    NUMBER(6,0)                           Indica o número da OS de serviço.    CHAVE PRIMÁRIA (PK)                        —
PCORDEMSERVICOI                     NUMOS    NUMBER(6,0)                           Indica o número ordem de Serviço.            OPERACIONAL                        —
PCORDEMSERVICOI                   CODPROD    NUMBER(6,0)                                 Indica o código do produto.            OPERACIONAL                        —
PCORDEMSERVICOI                   CODFUNC    NUMBER(8,0)                             Indica o código do funcionário.            OPERACIONAL                        —
PCORDEMSERVICOI                     PRECO   NUMBER(24,6)                                  Indica o preço do serviço.            OPERACIONAL                        —
PCORDEMSERVICOI                  DTINICIO           DATE      Indica a data e hora de inicio da execução do serviço.            OPERACIONAL                        —
PCORDEMSERVICOI                   DTFINAL           DATE          Indica a data e hora final da execução do serviço.            OPERACIONAL                        —
PCORDEMSERVICOI         PERCALIQISSRETIDA    NUMBER(8,4)                        Percentual de alíquota retenção ISS.            OPERACIONAL                        —
PCORDEMSERVICOI                  RETERISS    VARCHAR2(1)            Se ISS retido sobre o valor do serviço prestado.            OPERACIONAL                        —
PCORDEMSERVICOI                     PUNIT   NUMBER(24,6)                                  Preço unitário do serviço.            OPERACIONAL                        —
PCORDEMSERVICOI        TITULOLEVANTAMENTO  VARCHAR2(100)                                         titulo levantamento            OPERACIONAL                        —
PCORDEMSERVICOI       DETALHELEVANTAMENTO VARCHAR2(4000)                                     detalhe do levantamento            OPERACIONAL                        —
PCORDEMSERVICOI             RETERINSSCPRB    VARCHAR2(1)                                                  Reter INSS            OPERACIONAL                        —
PCORDEMSERVICOI CODIGOINDICATIVOSUSPENSAO   VARCHAR2(14)                              Código Indicativo de Suspensão            OPERACIONAL                        —
PCORDEMSERVICOI               CODDEPOSITO   NUMBER(10,0) Código do depósito onde o estoque esta armazenado na filial            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*