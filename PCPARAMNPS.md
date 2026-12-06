# 📊 Tabela: PCPARAMNPS

### Estrutura de Colunas e Restrições

    Tabela                 Coluna   Tipo/Tamanho                                                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPARAMNPS                URLBASE  VARCHAR2(100)                                                                   Url base da API do NPS            OPERACIONAL                        —
PCPARAMNPS     CHAVE_AUTENTICACAO  VARCHAR2(255)                                                       Hash de autenticação da API do NPS            OPERACIONAL                        —
PCPARAMNPS                  ATIVO    VARCHAR2(1)                                              Indica se está com integração com NPS ativo            OPERACIONAL                        —
PCPARAMNPS              DATA_ERRO           DATE               Data do último erro retornado pela API. Qualquer retorno diferente de 0200            OPERACIONAL                        —
PCPARAMNPS      TEMPO_INATIVIDADE    NUMBER(5,0) Tempo, em horas, que a integração ficará inoperante a partir da data/hora do último erro            OPERACIONAL                        —
PCPARAMNPS               LOG_ERRO VARCHAR2(2000)            Campo responsável por gravar o log de erro para verificação da causa do erro.            OPERACIONAL                        —
PCPARAMNPS                   NOME   VARCHAR2(30)                                                                        Nome do parâmetro            OPERACIONAL                        —
PCPARAMNPS TEMPOPROXIMAREQUISICAO    NUMBER(5,0)                                           Tempo em horas para fazer a próxima requisição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*