# 📊 Tabela: PCLICITTIPODOCUMENTO

### Estrutura de Colunas e Restrições

              Tabela                 Coluna Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLICITTIPODOCUMENTO       CODTIPODOCUMENTO  NUMBER(6,0)            Codigo do tipo de documento    CHAVE PRIMÁRIA (PK)                        —
PCLICITTIPODOCUMENTO              DESCRICAO VARCHAR2(80)                 Descrição do documento            OPERACIONAL                        —
PCLICITTIPODOCUMENTO         TIPOREFERENCIA  VARCHAR2(1) Referencia do documento(Ex: E-Empresa)            OPERACIONAL                        —
PCLICITTIPODOCUMENTO   INCLUIRLISTAPRECOCOT  VARCHAR2(1)                         Inclusao lista            OPERACIONAL                        —
PCLICITTIPODOCUMENTO         USOHABILITACAO  VARCHAR2(1)                     Uso da Habilitação            OPERACIONAL                        —
PCLICITTIPODOCUMENTO            USOPROPOSTA  VARCHAR2(1)                        Uso da proposta            OPERACIONAL                        —
PCLICITTIPODOCUMENTO      USOCREDENCIAMENTO  VARCHAR2(1)                  Uso do credenciamento            OPERACIONAL                        —
PCLICITTIPODOCUMENTO         ORDEMIMPRESSAO  NUMBER(3,0)                     Ordem da impressão            OPERACIONAL                        —
PCLICITTIPODOCUMENTO    ORDEMIMPHABILITACAO  NUMBER(3,0)                   Ordem da habilitação            OPERACIONAL                        —
PCLICITTIPODOCUMENTO       ORDEMIMPPROPOSTA  NUMBER(3,0)                      Ordem da proposta            OPERACIONAL                        —
PCLICITTIPODOCUMENTO ORDEMIMPCREDENCIAMENTO  NUMBER(3,0)                Ordem do credenciamento            OPERACIONAL                        —
PCLICITTIPODOCUMENTO             USOTECNICO  VARCHAR2(1)                       Fins uso tecnico            OPERACIONAL                        —
PCLICITTIPODOCUMENTO        USOPOSLICITACAO  VARCHAR2(1)                     Uso após licitação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*