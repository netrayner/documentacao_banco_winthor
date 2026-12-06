# 📊 Tabela: PCCOMISSAOREGIAO

### Estrutura de Colunas e Restrições

          Tabela          Coluna Tipo/Tamanho                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMISSAOREGIAO        CODFAIXA  NUMBER(8,0)                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSAOREGIAO       NUMREGIAO  NUMBER(4,0)                                                         Sem descrição            OPERACIONAL                        —
PCCOMISSAOREGIAO      PERDESCINI NUMBER(12,6)                                                         Sem descrição            OPERACIONAL                        —
PCCOMISSAOREGIAO      PERDESCFIM NUMBER(12,6)                                                         Sem descrição            OPERACIONAL                        —
PCCOMISSAOREGIAO          PERCOM  NUMBER(8,4)                                                         Sem descrição            OPERACIONAL                        —
PCCOMISSAOREGIAO            TIPO  VARCHAR2(2)                                                         Sem descrição            OPERACIONAL                        —
PCCOMISSAOREGIAO         CODEPTO  NUMBER(6,0)                                                         Sem descrição            OPERACIONAL                        —
PCCOMISSAOREGIAO          CODSEC  NUMBER(6,0)                                                         Sem descrição            OPERACIONAL                        —
PCCOMISSAOREGIAO         CODPROD  NUMBER(6,0)                                                         Sem descrição            OPERACIONAL                        —
PCCOMISSAOREGIAO       CODFILIAL  VARCHAR2(2)            Código da filial na qual a comissão será válida.            OPERACIONAL                        —
PCCOMISSAOREGIAO        DTINICIO         DATE                                 Data do início de vigência.            OPERACIONAL                        —
PCCOMISSAOREGIAO           DTFIM         DATE                                  Data do final de vigência.            OPERACIONAL                        —
PCCOMISSAOREGIAO    TIPOVENDEDOR  VARCHAR2(1) Informa se a comissão é diferenciada pelo tipo de vendedor.            OPERACIONAL                        —
PCCOMISSAOREGIAO       PERCOMEXT  NUMBER(8,4)                                  % de comissão RCA externo.            OPERACIONAL                        —
PCCOMISSAOREGIAO       PERCOMINT  NUMBER(8,4)                                  % de comissão RCA interno.            OPERACIONAL                        —
PCCOMISSAOREGIAO      DTCADASTRO         DATE                 Data que o registro foi inserido na tabela.            OPERACIONAL                        —
PCCOMISSAOREGIAO CODFUNCCADASTRO  NUMBER(8,0)           Código do funcionário que cadastrou a informação.            OPERACIONAL                        —
PCCOMISSAOREGIAO        DTULTALT         DATE             Data da última vez que o registro foi alterado.            OPERACIONAL                        —
PCCOMISSAOREGIAO   CODFUNCULTALT  NUMBER(8,0)      Código do funcionário que realizou a última alteração.            OPERACIONAL                        —
PCCOMISSAOREGIAO    CODLINHAPROD  NUMBER(6,0)                                             Código da Linha            OPERACIONAL                        —
PCCOMISSAOREGIAO      DTMXSALTER         DATE                                                         Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*