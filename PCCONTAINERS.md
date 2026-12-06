# 📊 Tabela: PCCONTAINERS

### Estrutura de Colunas e Restrições

      Tabela             Coluna  Tipo/Tamanho                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTAINERS IDCONTROLEEMBARQUE  VARCHAR2(20)                         Identificação do controle de embarque.    CHAVE PRIMÁRIA (PK)                        —
PCCONTAINERS        IDCONTAINER  VARCHAR2(20)                                     Identificação do container    CHAVE PRIMÁRIA (PK)                        —
PCCONTAINERS    DTPREVDEVOLUCAO          DATE                                Data de previsão para devolução            OPERACIONAL                        —
PCCONTAINERS        DTDEVOLUCAO          DATE                                                 Data devolução            OPERACIONAL                        —
PCCONTAINERS             LACRES VARCHAR2(300) Descrição dos números que identificam os lacres dos containers            OPERACIONAL                        —
PCCONTAINERS      TIPOCONTAINER VARCHAR2(200)                    Descrição para definir o tipo do container.            OPERACIONAL                        —
PCCONTAINERS          DTCHEGADA          DATE                                  Data de chegada do container.            OPERACIONAL                        —
PCCONTAINERS       DIASCARENCIA   NUMBER(6,0)                                               Dias de carência            OPERACIONAL                        —
PCCONTAINERS           VLDIARIA  NUMBER(12,4)                                                Valor da diária            OPERACIONAL                        —
PCCONTAINERS          VLCOTACAO  NUMBER(12,4)                                       Valor unitário da moeda             OPERACIONAL                        —
PCCONTAINERS         DTCADASTRO          DATE                                 Data de cadastro do containers            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*