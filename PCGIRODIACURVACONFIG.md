# 📊 Tabela: PCGIRODIACURVACONFIG

### Estrutura de Colunas e Restrições

              Tabela        Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGIRODIACURVACONFIG     CODFILIAL  VARCHAR2(2)                               Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCGIRODIACURVACONFIG    TIPOMEDIDA  VARCHAR2(1)      Tipo da medida: Faturamento ou Quantidade    CHAVE PRIMÁRIA (PK)                        —
PCGIRODIACURVACONFIG    TIPOTABELA VARCHAR2(50) Tipo da tabela: Curva, sub-curva ou frequência    CHAVE PRIMÁRIA (PK)                        —
PCGIRODIACURVACONFIG         CHAVE VARCHAR2(30)    Chave do registro conforme o tipo da tabela    CHAVE PRIMÁRIA (PK)                        —
PCGIRODIACURVACONFIG       UTILIZA  VARCHAR2(1)                 Utiliza ou não na configuração            OPERACIONAL                        —
PCGIRODIACURVACONFIG    DTCADASTRO         DATE                               Data de cadastro            OPERACIONAL                        —
PCGIRODIACURVACONFIG CODUSUARIOCAD  NUMBER(8,0)                Código do usuário que cadastrou            OPERACIONAL                        —
PCGIRODIACURVACONFIG   DTALTERACAO         DATE                              Data de alteração            OPERACIONAL                        —
PCGIRODIACURVACONFIG CODUSUARIOALT  NUMBER(8,0)                  Código do usuário que alterou            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*