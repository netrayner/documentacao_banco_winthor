# 📊 Tabela: PCFILACADASTROECOMMERCE

### Estrutura de Colunas e Restrições

                 Tabela          Coluna Tipo/Tamanho       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILACADASTROECOMMERCE              ID NUMBER(10,0) Identificador de registro    CHAVE PRIMÁRIA (PK)                        —
PCFILACADASTROECOMMERCE CODIGOECOMMERCE NUMBER(10,0)      Código do ecommerce            OPERACIONAL                        —
PCFILACADASTROECOMMERCE     TIPOPRODUTO VARCHAR2(50)           Tipo de produto            OPERACIONAL                        —
PCFILACADASTROECOMMERCE       CODIGOERP NUMBER(10,0)            Código do ERP            OPERACIONAL                        —
PCFILACADASTROECOMMERCE  TIPOINTEGRACAO VARCHAR2(50)      Tipo de integração            OPERACIONAL                        —
PCFILACADASTROECOMMERCE            ACAO VARCHAR2(50)                    Ação            OPERACIONAL                        —
PCFILACADASTROECOMMERCE            DATA         DATE         Data da inclusão            OPERACIONAL                        —
PCFILACADASTROECOMMERCE    CODIGOFILIAL  VARCHAR2(2)         Código da filial            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*