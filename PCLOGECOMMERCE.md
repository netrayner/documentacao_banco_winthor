# 📊 Tabela: PCLOGECOMMERCE

### Estrutura de Colunas e Restrições

        Tabela          Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGECOMMERCE              ID NUMBER(10,0)         Identificador de registro    CHAVE PRIMÁRIA (PK)                        —
PCLOGECOMMERCE            DATA         DATE     Data de inclusão do registro            OPERACIONAL                        —
PCLOGECOMMERCE            ACAO VARCHAR2(50)                    Ações do log            OPERACIONAL                        —
PCLOGECOMMERCE  TIPOINTEGRACAO VARCHAR2(50)              Tipo de integração            OPERACIONAL                        —
PCLOGECOMMERCE         TIPOLOG VARCHAR2(50)                       Tipo de log            OPERACIONAL                        —
PCLOGECOMMERCE    CODIGOWITHOR NUMBER(10,0)                Código do winthor            OPERACIONAL                        —
PCLOGECOMMERCE CODIGOECOMMERCE NUMBER(10,0)              Código do ecommerce            OPERACIONAL                        —
PCLOGECOMMERCE        FILIALID NUMBER(10,0) Identificador da filial ecommerce CHAVE ESTRANGEIRA (FK)          PCFILIALECOMMERCE
PCLOGECOMMERCE         DETALHE         CLOB                   Detalhes do log            OPERACIONAL                        —
PCLOGECOMMERCE       MENSSAGEM         CLOB                   Mensagem do log            OPERACIONAL                        —
PCLOGECOMMERCE   FILIALWINTHOR NUMBER(10,0)   Identificador da filial winthor            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*