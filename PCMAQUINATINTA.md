# 📊 Tabela: PCMAQUINATINTA

### Estrutura de Colunas e Restrições

        Tabela                 Coluna Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMAQUINATINTA             CODMAQUINA  NUMBER(4,0)                                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMAQUINATINTA       DESCMAQUINATINTA VARCHAR2(40)                                          Sem descrição            OPERACIONAL                        —
PCMAQUINATINTA            TIPOMAQUINA  VARCHAR2(1)                                          Sem descrição            OPERACIONAL                        —
PCMAQUINATINTA                CODEPTO  NUMBER(6,0) CADASTRO DO DEPARTAMENTO DA MAQUINA DE TINTA            OPERACIONAL                        —
PCMAQUINATINTA                 CODSEC  NUMBER(6,0)        CADASTRO DA SEÇÃO DA MAQUINA DE TINTA            OPERACIONAL                        —
PCMAQUINATINTA              CODFORNEC  NUMBER(6,0)   CADASTRO DO FORNECEDOR DA MAQUINA DE TINTA            OPERACIONAL                        —
PCMAQUINATINTA           CODCATEGORIA  NUMBER(6,0)    CADASTRO DA CATEGORIA DA MAQUINA DE TINTA            OPERACIONAL                        —
PCMAQUINATINTA DESCONSIDERARPIGMENTOS  VARCHAR2(1)            DESCONSIDERAR PREÇO DOS PIGMENTOS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*