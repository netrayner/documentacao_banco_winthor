# 📊 Tabela: PCROTULO

### Estrutura de Colunas e Restrições

  Tabela            Coluna Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCROTULO                ID VARCHAR2(40)               ID do rótulo    CHAVE PRIMÁRIA (PK)                        —
PCROTULO        NOMEEDITOR VARCHAR2(30)                        Sem descrição            OPERACIONAL                        —
PCROTULO      VALORDEFAULT VARCHAR2(15) Valor de default do rótulo            OPERACIONAL                        —
PCROTULO      VALORCHECKED VARCHAR2(15)                        Sem descrição            OPERACIONAL                        —
PCROTULO CRIADOPELOCLIENTE      CHAR(1)                        Sem descrição            OPERACIONAL                        —
PCROTULO        DTCADASTRO         DATE           Data de cadastro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*