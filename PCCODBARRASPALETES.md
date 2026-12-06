# 📊 Tabela: PCCODBARRASPALETES

### Estrutura de Colunas e Restrições

            Tabela       Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCODBARRASPALETES       CODIGO NUMBER(10,0) Código único para o código de barras    CHAVE PRIMÁRIA (PK)                        —
PCCODBARRASPALETES CODIGOBARRAS VARCHAR2(80)           Código de barras do palete    CHAVE PRIMÁRIA (PK)                        —
PCCODBARRASPALETES   DTCADASTRO         DATE                     Data do cadastro            OPERACIONAL                        —
PCCODBARRASPALETES   CODFUNCCAD  NUMBER(6,0)  Código do funcionário que cadastrou            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*