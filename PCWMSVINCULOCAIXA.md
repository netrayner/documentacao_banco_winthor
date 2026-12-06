# 📊 Tabela: PCWMSVINCULOCAIXA

### Estrutura de Colunas e Restrições

           Tabela           Coluna Tipo/Tamanho                                                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWMSVINCULOCAIXA        CODFILIAL  VARCHAR2(2)                                              Codigo da Filial que esta sendo feita a conferencia            OPERACIONAL                        —
PCWMSVINCULOCAIXA         CODCAIXA  NUMBER(8,0)                                                            Codigo da caixa que vai ser vinculada            OPERACIONAL                        —
PCWMSVINCULOCAIXA            NUMOS NUMBER(10,0)                                                               Numero da OS que vai ser vinculada            OPERACIONAL                        —
PCWMSVINCULOCAIXA      NUMTRANSWMS NUMBER(10,0)                                                                    Indica o numero transacao WMS            OPERACIONAL                        —
PCWMSVINCULOCAIXA           NUMPED NUMBER(10,0)                                                                        Indica o numero do pedido            OPERACIONAL                        —
PCWMSVINCULOCAIXA           NUMCAR  NUMBER(8,0)                                                                  Indica o numero do carregamento            OPERACIONAL                        —
PCWMSVINCULOCAIXA      DATAVINCULO TIMESTAMP(3)                                                                      Data da associacao da caixa            OPERACIONAL                        —
PCWMSVINCULOCAIXA        DTESTORNO TIMESTAMP(6)                                                                                  Data do estorno            OPERACIONAL                        —
PCWMSVINCULOCAIXA        MATRICULA  NUMBER(8,0)                                                                          Matricula do conferente            OPERACIONAL                        —
PCWMSVINCULOCAIXA          USUARIO VARCHAR2(80)                                                           Usuario que esta fazendo a conferencia            OPERACIONAL                        —
PCWMSVINCULOCAIXA        CODROTINA NUMBER(10,0)                                          Codigo da rotina que esta sendo realizada a conferencia            OPERACIONAL                        —
PCWMSVINCULOCAIXA       DTEMBARQUE TIMESTAMP(6)                                                                                 Data do embarque            OPERACIONAL                        —
PCWMSVINCULOCAIXA        EMBARCADO  VARCHAR2(1)                                                                Se a caixa foi embarca Sim ou Nao            OPERACIONAL                        —
PCWMSVINCULOCAIXA        RETORNADO  VARCHAR2(1) Se a caixa foi retornada Sim ou Nao indicando que a caixa foi devolvida no retorno do motorista.            OPERACIONAL                        —
PCWMSVINCULOCAIXA MATRICULARETORNO  NUMBER(8,0)                                            Matrícula do usuário que realizou o retorno da caixa.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*