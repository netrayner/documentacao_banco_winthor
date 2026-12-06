# 📊 Tabela: PCAPLICATIVO

### Estrutura de Colunas e Restrições

      Tabela         Coluna  Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAPLICATIVO           DATA          DATE              Data de inclusão do agente            OPERACIONAL                        —
PCAPLICATIVO      DESCRICAO VARCHAR2(100)                     Descrição do agente            OPERACIONAL                        —
PCAPLICATIVO         VERSAO   NUMBER(4,0)                        Versão do agente            OPERACIONAL                        —
PCAPLICATIVO     APLICATIVO          BLOB      Agente em forma de arquivo binário            OPERACIONAL                        —
PCAPLICATIVO        CODHASH  VARCHAR2(32)                          Hash calculado            OPERACIONAL                        —
PCAPLICATIVO     HASHCODIGO  VARCHAR2(50)                        Campo HashCodigo            OPERACIONAL                        —
PCAPLICATIVO EXECUTARVIADLL   VARCHAR2(1) Se o aplicativo será executado pela DLL            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*