# 📊 Tabela: PCARQUIVOCONTABIL

### Estrutura de Colunas e Restrições

           Tabela           Coluna  Tipo/Tamanho                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCARQUIVOCONTABIL       CODARQCONT  NUMBER(10,0)                      Indica código de controle do arquivo.    CHAVE PRIMÁRIA (PK)                        —
PCARQUIVOCONTABIL        CODFILIAL   VARCHAR2(2)                                            Cód. Da filial.    CHAVE PRIMÁRIA (PK)                        —
PCARQUIVOCONTABIL        DTGERACAO          DATE                                Data da geracao do arquivo.            OPERACIONAL                        —
PCARQUIVOCONTABIL           PERINI          DATE Periodo inicial que foi escolhido para geração do arquivo.            OPERACIONAL                        —
PCARQUIVOCONTABIL           PERFIM          DATE   Periodo final que foi escolhido para geração do arquivo.            OPERACIONAL                        —
PCARQUIVOCONTABIL         REGISTRO          CLOB                                            Arquivo gerado.            OPERACIONAL                        —
PCARQUIVOCONTABIL          TIPOARQ   VARCHAR2(1)                                           Tipo do Arquivo.            OPERACIONAL                        —
PCARQUIVOCONTABIL           ROTINA  VARCHAR2(40)                Rotina do Winthor que foi gerado o arquivo.            OPERACIONAL                        —
PCARQUIVOCONTABIL           VERSAO  VARCHAR2(20)               Qual a versão da rotina que gerou o arquivo.            OPERACIONAL                        —
PCARQUIVOCONTABIL        DESCRICAO VARCHAR2(300)                                    Nome do arquivo gerado.            OPERACIONAL                        —
PCARQUIVOCONTABIL      HORAGERACAO  VARCHAR2(10)                       Horário em que foi gerado o arquivo.            OPERACIONAL                        —
PCARQUIVOCONTABIL TIPOESCRITURACAO   VARCHAR2(1)            Indica qual a forma de escrituração foi gerada.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*