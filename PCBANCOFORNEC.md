# 📊 Tabela: PCBANCOFORNEC

### Estrutura de Colunas e Restrições

       Tabela        Coluna  Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBANCOFORNEC     CODFORNEC   NUMBER(6,0)                  Código do Fornecedor.    CHAVE PRIMÁRIA (PK)                        —
PCBANCOFORNEC          IBAN  VARCHAR2(20)          Identificação do código iBan.    CHAVE PRIMÁRIA (PK)                        —
PCBANCOFORNEC         BANCO  VARCHAR2(10)                Identificação do Banco.            OPERACIONAL                        —
PCBANCOFORNEC       AGENCIA  VARCHAR2(10)              Identificação da Agência.            OPERACIONAL                        —
PCBANCOFORNEC CONTACORRENTE  VARCHAR2(20)          Identificação conta corrente.            OPERACIONAL                        —
PCBANCOFORNEC         SWIFT  VARCHAR2(20)   Código Swift emitido pelo banqueiro.            OPERACIONAL                        —
PCBANCOFORNEC      ENDERECO VARCHAR2(200) Endereço completo da agência bancária.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*