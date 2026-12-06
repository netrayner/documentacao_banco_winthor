# 📊 Tabela: PCAUTORIZXML

### Estrutura de Colunas e Restrições

      Tabela              Coluna Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAUTORIZXML                TIPO  VARCHAR2(1) Define se o cadastro é um Cliente 'C' ou Fornecedor 'F'     CHAVE PRIMÁRIA (PK)                        —
PCAUTORIZXML              CODIGO  NUMBER(6,0)     Código do Fornecedor ou cliente de acordo com o TIPO    CHAVE PRIMÁRIA (PK)                        —
PCAUTORIZXML           CODFILIAL  VARCHAR2(2)                                         Código da Filial    CHAVE PRIMÁRIA (PK)                        —
PCAUTORIZXML          TIPOPESSOA  VARCHAR2(1)                        Tipo de pessoa Física ou Jurídica            OPERACIONAL                        —
PCAUTORIZXML                 CGC VARCHAR2(18)                CGC ou CPF de acordo com o TIPO de pessoa    CHAVE PRIMÁRIA (PK)                        —
PCAUTORIZXML         RAZAOSOCIAL VARCHAR2(60)                                             Razão Social            OPERACIONAL                        —
PCAUTORIZXML           DESCRICAO VARCHAR2(60)                                                Descrição            OPERACIONAL                        —
PCAUTORIZXML  CODFORNECPRODVENDA  NUMBER(6,0)                      Cód. Fornecedor do produto na venda            OPERACIONAL                        —
PCAUTORIZXML CODFORNECAUTORIZADO  NUMBER(6,0)       Cód. Fornecedor autorizado a fazer download do xml            OPERACIONAL                        —
PCAUTORIZXML      CGCAUTORIZAXML VARCHAR2(14)                      CNPJ/CPF do autorizado a baixar XML            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*