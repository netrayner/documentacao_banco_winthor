# 📊 Tabela: PCLOGCOBMAG

### Estrutura de Colunas e Restrições

     Tabela           Coluna  Tipo/Tamanho                                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGCOBMAG CODSUBOCORRENCIA   VARCHAR2(4)                                                                                                 Sem descrição            OPERACIONAL                        —
PCLOGCOBMAG    CODOCORRENCIA   VARCHAR2(2)                                                                                                 Sem descrição            OPERACIONAL                        —
PCLOGCOBMAG    NUMTRANSVENDA  NUMBER(10,0)                                                                                                 Sem descrição            OPERACIONAL                        —
PCLOGCOBMAG             DATA          DATE                                                                                                 Sem descrição            OPERACIONAL                        —
PCLOGCOBMAG          CODFUNC   NUMBER(8,0)                                                                                                 Sem descrição            OPERACIONAL                        —
PCLOGCOBMAG        CODFILIAL   NUMBER(8,0)                                                                                                 Sem descrição            OPERACIONAL                        —
PCLOGCOBMAG         CODBANCO   NUMBER(8,0)                                                                                                 Sem descrição            OPERACIONAL                        —
PCLOGCOBMAG            PREST   VARCHAR2(2)                                                                                                 Sem descrição            OPERACIONAL                        —
PCLOGCOBMAG         VLCUSTAS  NUMBER(16,3)                                                                                                 Sem descrição            OPERACIONAL                        —
PCLOGCOBMAG       VLDESPESAS  NUMBER(16,3)                                                                                                 Sem descrição            OPERACIONAL                        —
PCLOGCOBMAG      CODFILIALCM   VARCHAR2(2) Novo campo para código da filial, criado para substituir campo de filial já existente (CODFILIAL).             OPERACIONAL                        —
PCLOGCOBMAG        DTGERACAO          DATE                                                                     Data Geração Arquivo de Retorno            OPERACIONAL                        —
PCLOGCOBMAG      NOSSONUMBCO  VARCHAR2(30)                                                        Nosso Numero do Registro Processado na Baixa            OPERACIONAL                        —
PCLOGCOBMAG       ARQRETORNO VARCHAR2(300)                                                     Conteúdo do caminho e nome do arquivo de baixa.            OPERACIONAL                        —
PCLOGCOBMAG          USUARIO  VARCHAR2(50)                                                 Usuario do windows que processou a baixa do arquivo            OPERACIONAL                        —
PCLOGCOBMAG          MAQUINA  VARCHAR2(50)                                                    Nome da maquina que processou a baixa do arquivo            OPERACIONAL                        —
PCLOGCOBMAG       ROTINALANC   NUMBER(4,0)                                            Código da rotina onde foi processada a baixa do aqrquivo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*