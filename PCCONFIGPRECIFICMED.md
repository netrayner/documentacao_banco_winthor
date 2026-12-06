# 📊 Tabela: PCCONFIGPRECIFICMED

### Estrutura de Colunas e Restrições

             Tabela                        Coluna  Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFIGPRECIFICMED                     CODFILIAL   VARCHAR2(2)                                     Código    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGPRECIFICMED    APRESENTARDESC2DESCREPASSE   VARCHAR2(1)                Apresentar desconto repasse            OPERACIONAL                        —
PCCONFIGPRECIFICMED         DTFINATUVLVENDAMESMED          DATE             Data final de ultima venda mês            OPERACIONAL                        —
PCCONFIGPRECIFICMED         DTINIATUVLVENDAMESMED   VARCHAR2(1)           Data inicial de ultima venda mês            OPERACIONAL                        —
PCCONFIGPRECIFICMED      IMPEDIRPRECOACIMAFABRICA   VARCHAR2(1)                   IMPEDIRPRECOACIMAFABRICA            OPERACIONAL                        —
PCCONFIGPRECIFICMED LISTAPROMOCOESPRECOMEDIOVENDA VARCHAR2(250)                         Lista de promoções            OPERACIONAL                        —
PCCONFIGPRECIFICMED             MARGEMPELABASERCA   VARCHAR2(1)                                     Margem            OPERACIONAL                        —
PCCONFIGPRECIFICMED          MODOGRAVACAORASCUNHO   VARCHAR2(1)                              Modo rascunho            OPERACIONAL                        —
PCCONFIGPRECIFICMED           NUMCASASDECDESCONTO   NUMBER(6,0)                   Numero de casas desconto            OPERACIONAL                        —
PCCONFIGPRECIFICMED       OPCAOPADRAOTIPOPOLITICA   VARCHAR2(1)                              Tipo politica            OPERACIONAL                        —
PCCONFIGPRECIFICMED         OPCAOPRECOMINIMOVENDA   VARCHAR2(1)               Opção preço mínimo de vendas            OPERACIONAL                        —
PCCONFIGPRECIFICMED            OPCAOSTCUSTOULTENT   VARCHAR2(1)        Opção de St custo da ultima entrada            OPERACIONAL                        —
PCCONFIGPRECIFICMED     PERCFINALCORRENTABILIDADE   NUMBER(5,2)             Percentual final contabilidade            OPERACIONAL                        —
PCCONFIGPRECIFICMED   PERCINICIALCORRENTABILIDADE   NUMBER(5,2)           Percentual inicial contabilidade            OPERACIONAL                        —
PCCONFIGPRECIFICMED                      PERCIRRF   NUMBER(5,2)                            Percentual IRRF            OPERACIONAL                        —
PCCONFIGPRECIFICMED                    PRAZOMEDIO   NUMBER(3,0)                                Prazo médio            OPERACIONAL                        —
PCCONFIGPRECIFICMED           PRECOFABRICAINICIAL   VARCHAR2(1)                      Preço fábrica inicial            OPERACIONAL                        —
PCCONFIGPRECIFICMED     QTDEDIASVENCIMENTOPROXIMO   NUMBER(9,0)              Quantidade dias próximo vecto            OPERACIONAL                        —
PCCONFIGPRECIFICMED  REGRATUALIZARPRECOPELAMARGEM   VARCHAR2(1)                  Utiliza preço pela margem            OPERACIONAL                        —
PCCONFIGPRECIFICMED                  TIPOCOMISSAO   VARCHAR2(2)                           Tipo de comissão            OPERACIONAL                        —
PCCONFIGPRECIFICMED             TIPORENTABILIDADE   VARCHAR2(1)                      Tipo de rentabilidade            OPERACIONAL                        —
PCCONFIGPRECIFICMED       USARPROMOUNICAFAIXAQTDE   VARCHAR2(1)                        Usar promoção única            OPERACIONAL                        —
PCCONFIGPRECIFICMED       USARUTILIZAPRECOFABRICA   VARCHAR2(1)                      Utiliza preço fábrica            OPERACIONAL                        —
PCCONFIGPRECIFICMED        MANTERCOMISSAOPROMOCAO   VARCHAR2(1) Define se irá Manter Comissões da Promoção            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*