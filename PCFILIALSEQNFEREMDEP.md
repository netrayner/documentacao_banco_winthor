# 📊 Tabela: PCFILIALSEQNFEREMDEP

### Estrutura de Colunas e Restrições

              Tabela            Coluna Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILIALSEQNFEREMDEP       CODREGISTRO NUMBER(10,0)               Código sequencial do registro no banco de dados            OPERACIONAL                        —
PCFILIALSEQNFEREMDEP           NUMNOTA NUMBER(10,0)                                                Numero da nota            OPERACIONAL                        —
PCFILIALSEQNFEREMDEP             SERIE  VARCHAR2(3)                                                 Serie da nota            OPERACIONAL                        —
PCFILIALSEQNFEREMDEP      CODFILIALEMI  VARCHAR2(2)                           Código da filial de emissão da nota            OPERACIONAL                        —
PCFILIALSEQNFEREMDEP CODFILIALDEPOSITO  VARCHAR2(2) Código da filial que é deposito(que vai receber a mercadoria)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*