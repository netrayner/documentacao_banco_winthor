# 📊 Tabela: PCLISTACOTACAO

### Estrutura de Colunas e Restrições

        Tabela     Coluna Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLISTACOTACAO CODCOTACAO  NUMBER(6,0)                Código da cotação            OPERACIONAL                        —
PCLISTACOTACAO       DATA         DATE                  Data da cotação            OPERACIONAL                        —
PCLISTACOTACAO  CODFILIAL  VARCHAR2(2)      Código da filial da cotação            OPERACIONAL                        —
PCLISTACOTACAO NOMEOBJETO VARCHAR2(33) Nome do objeto do banco de dados            OPERACIONAL                        —
PCLISTACOTACAO     CODIGO  VARCHAR2(8)                   Valor do campo            OPERACIONAL                        —
PCLISTACOTACAO DTEXCLUSAO         DATE     Data de exclusao do registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*