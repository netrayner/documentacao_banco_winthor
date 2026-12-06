# 📊 Tabela: PCGIRODIACURVAVALOR

### Estrutura de Colunas e Restrições

             Tabela           Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGIRODIACURVAVALOR        CODFILIAL  VARCHAR2(2)                          Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCGIRODIACURVAVALOR       TIPOMEDIDA  VARCHAR2(1) Tipo da medida: Faturamento ou Quantidade    CHAVE PRIMÁRIA (PK)                        —
PCGIRODIACURVAVALOR            CHAVE VARCHAR2(30)                           Código da chave    CHAVE PRIMÁRIA (PK)                        —
PCGIRODIACURVAVALOR       CHAVECURVA VARCHAR2(30)                    Código da chave: Curva            OPERACIONAL                        —
PCGIRODIACURVAVALOR    CHAVESUBCURVA VARCHAR2(30)                 Código da chave: SubCurva            OPERACIONAL                        —
PCGIRODIACURVAVALOR  CHAVEFREQUENCIA VARCHAR2(30)               Código da chave: Frequência            OPERACIONAL                        —
PCGIRODIACURVAVALOR            VALOR NUMBER(18,6)                     Valor da configuração            OPERACIONAL                        —
PCGIRODIACURVAVALOR DIASANALISECURVA  NUMBER(4,0)                  Dias de análise da curva            OPERACIONAL                        —
PCGIRODIACURVAVALOR   DTCONSOLIDACAO         DATE                      Data da consolidação            OPERACIONAL                        —
PCGIRODIACURVAVALOR       DTCADASTRO         DATE                          Data de cadastro            OPERACIONAL                        —
PCGIRODIACURVAVALOR    CODUSUARIOCAD  NUMBER(8,0)           Código do usuário que cadastrou            OPERACIONAL                        —
PCGIRODIACURVAVALOR      DTALTERACAO         DATE                         Data de alteração            OPERACIONAL                        —
PCGIRODIACURVAVALOR    CODUSUARIOALT  NUMBER(8,0)             Código do usuário que alterou            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*