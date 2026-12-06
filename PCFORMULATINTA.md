# 📊 Tabela: PCFORMULATINTA

### Estrutura de Colunas e Restrições

        Tabela                Coluna  Tipo/Tamanho                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORMULATINTA            CODMAQUINA   NUMBER(4,0)                                                                   Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCFORMULATINTA        CHAVEPRINCIPAL  VARCHAR2(40)                                                                   Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCFORMULATINTA          CODMONTADORA  VARCHAR2(40)                                                                   Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCFORMULATINTA            CODFORMULA  VARCHAR2(25)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMULATINTA              CODLINHA  VARCHAR2(40)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMULATINTA          CODSIGLAPAIS  VARCHAR2(40)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMULATINTA          CODQUALIDADE  VARCHAR2(40)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMULATINTA           ALTERNATIVA  VARCHAR2(10)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMULATINTA           DESCFORMULA  VARCHAR2(70)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMULATINTA                   ANO   NUMBER(4,0)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMULATINTA PESOESPECIFICOFORMULA NUMBER(24,18)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMULATINTA  CODIGOOEM_FABRICANTE VARCHAR2(400)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMULATINTA               CODBASE  VARCHAR2(40)                                                                   Sem descrição            OPERACIONAL                        —
PCFORMULATINTA            ANOINICIAL   NUMBER(4,0)        Determina o ano inicial dos carros que a cor da tinta atende.             OPERACIONAL                        —
PCFORMULATINTA              ANOFINAL   NUMBER(4,0)          Determina o ano final dos carros que a cor da tinta atende.             OPERACIONAL                        —
PCFORMULATINTA           NOMEPRODUTO VARCHAR2(100)    Identifica o nome do produto do qual a formula de tinta pertence.             OPERACIONAL                        —
PCFORMULATINTA        NOMESUBPRODUTO VARCHAR2(100) Identifica o nome do subproduto do qual a formula de tinta pertence.             OPERACIONAL                        —
PCFORMULATINTA              SITUACAO   VARCHAR2(1)                                          situação da formula de tinta    CHAVE PRIMÁRIA (PK)                        —
PCFORMULATINTA              CODGRUPO  VARCHAR2(10)                                                CÓD. DO GRUPO DA TINTA            OPERACIONAL                        —
PCFORMULATINTA            DTULTALTER          DATE                                                     Data de alteração            OPERACIONAL                        —
PCFORMULATINTA          DTIMPORTACAO          DATE                                                    Data de importação            OPERACIONAL                        —
PCFORMULATINTA    AUXILIARIMPORTACAO VARCHAR2(150)                                                   Auxiliar Importação            OPERACIONAL                        —
PCFORMULATINTA                   OBS VARCHAR2(200)                                        OBSERVAÇÃO DA FORMULA DE TINTA            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*