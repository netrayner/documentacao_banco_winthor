# 📊 Tabela: PCGIRODIACENARIO

### Estrutura de Colunas e Restrições

          Tabela        Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGIRODIACENARIO        CODIGO NUMBER(10,0)                         Código do cenário    CHAVE PRIMÁRIA (PK)                        —
PCGIRODIACENARIO     CODFILIAL  VARCHAR2(2)                          Código da filial            OPERACIONAL                        —
PCGIRODIACENARIO         NIVEL VARCHAR2(33)     Nível ou tabela de origem do registro            OPERACIONAL                        —
PCGIRODIACENARIO     NIVELITEM NUMBER(10,0)                           Código do nível            OPERACIONAL                        —
PCGIRODIACENARIO     CODFIGURA  NUMBER(6,0)                  Código da figura de giro            OPERACIONAL                        —
PCGIRODIACENARIO    TIPOMEDIDA  VARCHAR2(1) Tipo da medida: Faturamento ou quantidade            OPERACIONAL                        —
PCGIRODIACENARIO       FORMULA NUMBER(10,0)                         Código da fórmula            OPERACIONAL                        —
PCGIRODIACENARIO    FREQUENCIA VARCHAR2(30)                      Frequência de compra            OPERACIONAL                        —
PCGIRODIACENARIO     CODFORNEC  NUMBER(6,0)                      Código do fornecedor            OPERACIONAL                        —
PCGIRODIACENARIO    DTCADASTRO         DATE                          Data de cadastro            OPERACIONAL                        —
PCGIRODIACENARIO CODUSUARIOCAD  NUMBER(8,0)           Código do usuário que cadastrou            OPERACIONAL                        —
PCGIRODIACENARIO   DTALTERACAO         DATE                         Data de alteração            OPERACIONAL                        —
PCGIRODIACENARIO CODUSUARIOALT  NUMBER(8,0)             Código do usuário que alterou            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*