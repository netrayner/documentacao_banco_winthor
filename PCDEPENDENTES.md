# 📊 Tabela: PCDEPENDENTES

### Estrutura de Colunas e Restrições

       Tabela               Coluna  Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDEPENDENTES            CODFORNEC   NUMBER(6,0)       Código do fornecedor            OPERACIONAL                        —
PCDEPENDENTES        CODDEPENDENTE   NUMBER(6,0)       Código do dependente    CHAVE PRIMÁRIA (PK)                        —
PCDEPENDENTES                  CPF  VARCHAR2(11) Número de Inscrição no CPF            OPERACIONAL                        —
PCDEPENDENTES                 NOME VARCHAR2(200)         Nome do dependente            OPERACIONAL                        —
PCDEPENDENTES   RELACAODEPENDENCIA   NUMBER(6,0)     Relação de dependência            OPERACIONAL                        —
PCDEPENDENTES DESCRICAODEPENDENCIA  VARCHAR2(30)   Descrição da dependência            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*