# 📊 Tabela: PCLOGENVIOEMAILSERVIDOR

### Estrutura de Colunas e Restrições

                 Tabela       Coluna  Tipo/Tamanho                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGENVIOEMAILSERVIDOR NUMTRANSACAO  NUMBER(10,0)                                   Número de transação            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR  DATAEMISSAO          DATE                              Date de emissão do danfe            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR    MOVIMENTO   VARCHAR2(1) Tipo de movimento do danfe (E - Entrada ou S - Saída)            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR     CHAVENFE  VARCHAR2(44)                                       Chave de acesso            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR       NUMCAR   NUMBER(8,0)                                Número de carregamento            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR    DATAENVIO          DATE                                Data de envio do email            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR        EMAIL VARCHAR2(300)                                                 Email            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR    DIRETORIO VARCHAR2(100)                     Diretorio aonde foi gravado o pdf            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR     TERMINAL VARCHAR2(100)                                              Terminal            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR      MAQUINA VARCHAR2(100)                                               Máquina            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR     PROGRAMA VARCHAR2(100)                                       Rotina emissora            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR      USUARIO VARCHAR2(100)                                    Usuário da maquina            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR    CODFILIAL   VARCHAR2(2)                                      Código da Filial            OPERACIONAL                        —
PCLOGENVIOEMAILSERVIDOR       CODIGO  NUMBER(10,0)                                                Código    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*