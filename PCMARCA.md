# 📊 Tabela: PCMARCA

### Estrutura de Colunas e Restrições

 Tabela             Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMARCA           CODMARCA   NUMBER(8,0)                   Indica o código da marca.    CHAVE PRIMÁRIA (PK)                        —
PCMARCA              MARCA  VARCHAR2(40)                Indica o descrição da marca.            OPERACIONAL                        —
PCMARCA              ATIVO   VARCHAR2(1)    Indica se a marca esta ativa ou inativa.            OPERACIONAL                        —
PCMARCA         CODADWORDS VARCHAR2(200)                           Código do AdWords            OPERACIONAL                        —
PCMARCA DESCRICAOECOMMERCE VARCHAR2(400) Descrição da marca apresentado no ecommerce            OPERACIONAL                        —
PCMARCA     CODCAMPLOMADEE VARCHAR2(200)                     Código campanha Lomadee            OPERACIONAL                        —
PCMARCA             TITULO VARCHAR2(200)    Titulo da marca apresentado no ecommerce            OPERACIONAL                        —
PCMARCA         DTULTALTER          DATE       Data da ultima alteração do registro.            OPERACIONAL                        —
PCMARCA         DTCADASTRO          DATE                            Data de cadastro            OPERACIONAL                        —
PCMARCA       CODCOMPRADOR   NUMBER(8,0)                         Código do comprador            OPERACIONAL                        —
PCMARCA         DTMXSALTER          DATE                                         Sem descrição            OPERACIONAL                        —
PCMARCA          DTALTERC5  TIMESTAMP(6)                              DATA ALTERACAO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*