# 📊 Tabela: PCTABTRIB

### Estrutura de Colunas e Restrições

   Tabela                   Coluna  Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTABTRIB                  CODPROD   NUMBER(6,0)                                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCTABTRIB              CODFILIALNF   VARCHAR2(2)                                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCTABTRIB                UFDESTINO   VARCHAR2(2)                                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCTABTRIB                    CODST   NUMBER(4,0)                                                    Sem descrição            OPERACIONAL                        —
PCTABTRIB               DTULTALTER          DATE Utilizado para permitir carga parcial pela rotina 2001            OPERACIONAL                        —
PCTABTRIB         CODTRIBPISCOFINS   NUMBER(4,0)                           Código Tributação Pis/Cofins            OPERACIONAL                        —
PCTABTRIB          IDENTIFICARTRIB VARCHAR2(200)                    Indentificação do arquivo importado            OPERACIONAL                        —
PCTABTRIB       IDENTIFICARTRIBIPI VARCHAR2(200)                         Código de identificação do IPI            OPERACIONAL                        —
PCTABTRIB IDENTIFICARTRIBPISCOFINS VARCHAR2(200)                  Código de identificação do PIS/COFINS            OPERACIONAL                        —
PCTABTRIB               DTMXSALTER          DATE                                                    Sem descrição            OPERACIONAL                        —
PCTABTRIB      CODFILIALINTEGRACAO   NUMBER(3,0)                         Código da Filial de Integração            OPERACIONAL                        —
PCTABTRIB                DTALTERC5  TIMESTAMP(6)                                         Data alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*