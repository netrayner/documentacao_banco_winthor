# 📊 Tabela: PCLOGTRANSFVIRTRET

### Estrutura de Colunas e Restrições

            Tabela        Coluna Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGTRANSFVIRTRET      DTTRANSF         DATE                        Data da transferência            OPERACIONAL                        —
PCLOGTRANSFVIRTRET NUMTRANSVENDA NUMBER(11,0)                          Número da transação            OPERACIONAL                        —
PCLOGTRANSFVIRTRET       CODPROD  NUMBER(6,0)                            Código do produto            OPERACIONAL                        —
PCLOGTRANSFVIRTRET        NUMSEQ NUMBER(20,0) Número da sequeência do prodtuo na transação            OPERACIONAL                        —
PCLOGTRANSFVIRTRET PRECOORIGINAL NUMBER(18,6)                               Preço original            OPERACIONAL                        —
PCLOGTRANSFVIRTRET   PSEMIMPOSTO NUMBER(18,6)                            Preço sem imposto            OPERACIONAL                        —
PCLOGTRANSFVIRTRET       PERCIPI NUMBER(18,6)                            Percentual de IPI            OPERACIONAL                        —
PCLOGTRANSFVIRTRET       BASEIPI NUMBER(18,6)                                  Base de IPI            OPERACIONAL                        —
PCLOGTRANSFVIRTRET         VLIPI NUMBER(18,6)                                 Valor do IPI            OPERACIONAL                        —
PCLOGTRANSFVIRTRET        BASEST NUMBER(18,6)                                   Base do ST            OPERACIONAL                        —
PCLOGTRANSFVIRTRET            ST NUMBER(18,6)                                  Valor do ST            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*