# 📊 Tabela: PCFILAESTOQUEPRECO

### Estrutura de Colunas e Restrições

            Tabela         Coluna Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILAESTOQUEPRECO             ID NUMBER(10,0) Identifcação de registro            OPERACIONAL                        —
PCFILAESTOQUEPRECO    TIPOPRODUTO VARCHAR2(50)            Tipo de produto            OPERACIONAL                        —
PCFILAESTOQUEPRECO TIPOINTEGRACAO VARCHAR2(50)       Tipo de integração            OPERACIONAL                        —
PCFILAESTOQUEPRECO         CODIGO NUMBER(10,0)     Código filial estoque            OPERACIONAL                        —
PCFILAESTOQUEPRECO           ACAO VARCHAR2(50)                     Ação            OPERACIONAL                        —
PCFILAESTOQUEPRECO   CODIGOFILIAL NUMBER(10,0)          Código da filial            OPERACIONAL                        —
PCFILAESTOQUEPRECO           DATA         DATE          Data de inclusão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*