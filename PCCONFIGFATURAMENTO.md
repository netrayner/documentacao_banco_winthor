# 📊 Tabela: PCCONFIGFATURAMENTO

### Estrutura de Colunas e Restrições

             Tabela                    Coluna   Tipo/Tamanho                                                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFIGFATURAMENTO           CODCONFIGURACAO    NUMBER(6,0)                                                                          Identificador da tabela    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGFATURAMENTO                 CODFILIAL    VARCHAR2(2)                                                                                 Código da filial            OPERACIONAL                        —
PCCONFIGFATURAMENTO                 AUTOMACAO    VARCHAR2(1) Campo destinada a identificar se a configuracao será aplicada ao faturamento de forma automática            OPERACIONAL                        —
PCCONFIGFATURAMENTO            GATILHOINICIAL    NUMBER(4,0)                                  Gatilho utilizado para realizar faturamento de forma automática            OPERACIONAL                        —
PCCONFIGFATURAMENTO             GATILHOFILIAL    NUMBER(4,0)                                         Gatilho destinado para encerrar o faturamento automatico            OPERACIONAL                        —
PCCONFIGFATURAMENTO               CODCOBRANCA    VARCHAR2(4)                                                                               Código de cobranca            OPERACIONAL                        —
PCCONFIGFATURAMENTO         CODTRANSPORTADORA    NUMBER(6,0)                                                                         Código da transportadora            OPERACIONAL                        —
PCCONFIGFATURAMENTO           TIPOFATURAMENTO    VARCHAR2(3)                                                     Tipo do faturamento Ex: Pedido = P Carga = C            OPERACIONAL                        —
PCCONFIGFATURAMENTO              COMPLEMENTO1 VARCHAR2(4000)                                                                     Complemento do faturamento 1            OPERACIONAL                        —
PCCONFIGFATURAMENTO              COMPLEMENTO2 VARCHAR2(4000)                                                                     Complemento do faturamento 2            OPERACIONAL                        —
PCCONFIGFATURAMENTO              COMPLEMENTO3 VARCHAR2(4000)                                                                     Complemento do faturamento 3            OPERACIONAL                        —
PCCONFIGFATURAMENTO             CODCONFERENTE    NUMBER(8,0)                                                               Código do conferente da mercadoria            OPERACIONAL                        —
PCCONFIGFATURAMENTO                CODUSUARIO    NUMBER(8,0)                              Código do usuário com permissão a realizar o faturamento automático            OPERACIONAL                        —
PCCONFIGFATURAMENTO VALIDAGATILHOINDEPENDENTE    VARCHAR2(1)   Validar gatilhos da tabela PCCONFIGFATURAMENTOGATILHO independente do gatilho inicial ou final            OPERACIONAL                        —
PCCONFIGFATURAMENTO                 QTDMAXFAT    NUMBER(3,0)                        Definir em dias o prazo para considerar vendas no faturamento automatico             OPERACIONAL                        —
PCCONFIGFATURAMENTO          VALIDAGATILHORCA    VARCHAR2(1)   Validar gatilhos da tabela PCCONFIGFATURAMENTOGATILHO independente do gatilho inicial ou final            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*