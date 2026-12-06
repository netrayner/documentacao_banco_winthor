# 📊 Tabela: PCAUTCLIENTENFE

### Estrutura de Colunas e Restrições

         Tabela        Coluna Tipo/Tamanho       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAUTCLIENTENFE     CODFILIAL  VARCHAR2(2)             Código filial            OPERACIONAL                        —
PCAUTCLIENTENFE     NUMPEDECF NUMBER(10,0)         Número pedido ECF            OPERACIONAL                        —
PCAUTCLIENTENFE       NUMNOTA NUMBER(10,0)               Número nota            OPERACIONAL                        —
PCAUTCLIENTENFE      NUMCAIXA  NUMBER(4,0)              Número caixa            OPERACIONAL                        —
PCAUTCLIENTENFE     DTEMISSAO         DATE           Data de emissão            OPERACIONAL                        —
PCAUTCLIENTENFE NUMTRANSVENDA NUMBER(10,0) Número transação de venda            OPERACIONAL                        —
PCAUTCLIENTENFE       CPFCNPJ VARCHAR2(18)   CPF ou CNPJ autorizados            OPERACIONAL                        —
PCAUTCLIENTENFE        TIPOFJ  VARCHAR2(1)               Tipo pessoa            OPERACIONAL                        —
PCAUTCLIENTENFE        NUMPED NUMBER(10,0)             Número pedido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*