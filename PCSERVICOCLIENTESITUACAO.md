# 📊 Tabela: PCSERVICOCLIENTESITUACAO

### Estrutura de Colunas e Restrições

                  Tabela                       Coluna  Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSERVICOCLIENTESITUACAO                        FONTE VARCHAR2(255)                   Fonte de origem deste endereço            OPERACIONAL                        —
PCSERVICOCLIENTESITUACAO                       STATUS VARCHAR2(255)                               Situação cadastral            OPERACIONAL                        —
PCSERVICOCLIENTESITUACAO                   CODCLIENTE  NUMBER(10,0)                  Codigo identificador do cliente CHAVE ESTRANGEIRA (FK)           PCSERVICOCLIENTE
PCSERVICOCLIENTESITUACAO                 DATAREGISTRO          DATE                                 Data do registro            OPERACIONAL                        —
PCSERVICOCLIENTESITUACAO             DATAENCERRAMENTO          DATE                 Data do enceramento de atividade            OPERACIONAL                        —
PCSERVICOCLIENTESITUACAO            STATUSNORMALIZADO  VARCHAR2(50)                   Situação cadastral normalizada            OPERACIONAL                        —
PCSERVICOCLIENTESITUACAO           DATAULTIMACONSULTA          DATE  Data da ultima consulta da empresa no cadastral            OPERACIONAL                        —
PCSERVICOCLIENTESITUACAO        INFORMACOESADICIONAIS          CLOB                           Informações adicionais            OPERACIONAL                        —
PCSERVICOCLIENTESITUACAO            INSCRICAOESTADUAL  VARCHAR2(50)                               Inscrição estadual            OPERACIONAL                        —
PCSERVICOCLIENTESITUACAO        DATAALTERACAOCADASTRO          DATE Data da ultima alteração da empresa no cadastral            OPERACIONAL                        —
PCSERVICOCLIENTESITUACAO                  CODSITUACAO  NUMBER(10,0)              Código de identificação do endereço    CHAVE PRIMÁRIA (PK)                        —
PCSERVICOCLIENTESITUACAO RESPONSAVELALTERACAOCADASTRO VARCHAR2(255)   Nome do responsavel pela alteração do cadastro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*