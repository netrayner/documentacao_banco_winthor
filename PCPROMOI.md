# 📊 Tabela: PCPROMOI

### Estrutura de Colunas e Restrições

  Tabela                Coluna Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPROMOI           CODPROMOCAO  NUMBER(6,0)                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPROMOI               CODPROD  NUMBER(6,0)                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPROMOI              QTPONTOS NUMBER(10,4)                                                       Sem descrição            OPERACIONAL                        —
PCPROMOI                QTMETA  NUMBER(8,2)                                                       Sem descrição            OPERACIONAL                        —
PCPROMOI         QTPONTOSVALOR  NUMBER(8,2)                                                       Sem descrição            OPERACIONAL                        —
PCPROMOI       QTPONTOSCLIENTE  NUMBER(8,2)                                                       Sem descrição            OPERACIONAL                        —
PCPROMOI          QTPONTOSMETA  NUMBER(8,2)                                                       Sem descrição            OPERACIONAL                        —
PCPROMOI           VLCADAPONTO NUMBER(18,6)                                                       Sem descrição            OPERACIONAL                        —
PCPROMOI            QTMAXPONTO  NUMBER(8,2) Quantidade máxima de pontos neste produto/prod principal.            OPERACIONAL                        —
PCPROMOI          QTPONTOSPESO  NUMBER(8,2)                Quantidade de pontos por peso(KG) vendido.            OPERACIONAL                        —
PCPROMOI             QTMINITEM  NUMBER(8,0)                            Quantidade minima por produto.            OPERACIONAL                        —
PCPROMOI QTPESOMINIMOPONTUACAO  NUMBER(8,2)              Qtd. Peso mínimo para pontuação da campanha.            OPERACIONAL                        —
PCPROMOI            DTMXSALTER         DATE                                                       Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*