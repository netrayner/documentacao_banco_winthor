# 📊 Tabela: PCALIENACATEGORIA

### Estrutura de Colunas e Restrições

           Tabela       Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCALIENACATEGORIA    CODFORNEC  NUMBER(6,0)         Código do fornecedor            OPERACIONAL                        —
PCALIENACATEGORIA       CODSEC  NUMBER(6,0)   Código da sessão na rotina            OPERACIONAL                        —
PCALIENACATEGORIA CODCATEGORIA  NUMBER(6,0) Código da categoria alienada            OPERACIONAL                        —
PCALIENACATEGORIA    ALIENACAO VARCHAR2(40)                    Alienação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*