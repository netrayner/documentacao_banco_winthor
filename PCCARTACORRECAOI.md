# 📊 Tabela: PCCARTACORRECAOI

### Estrutura de Colunas e Restrições

          Tabela                Coluna   Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCARTACORRECAOI      NUMCARTACORRECAO   NUMBER(10,0)                            Sem descrição            OPERACIONAL                        —
PCCARTACORRECAOI        IDITEMCORRECAO    NUMBER(3,0)                            Sem descrição            OPERACIONAL                        —
PCCARTACORRECAOI DESCRICAOITEMCORRECAO  VARCHAR2(100)                            Sem descrição            OPERACIONAL                        —
PCCARTACORRECAOI     DESCRICAOCORRECAO VARCHAR2(1000)                            Sem descrição            OPERACIONAL                        —
PCCARTACORRECAOI         GRUPOALTERADO   VARCHAR2(20) Grupo de informações alteradas            OPERACIONAL                        —
PCCARTACORRECAOI         CAMPOALTERADO   VARCHAR2(20)      Nome do campo modificado.            OPERACIONAL                        —
PCCARTACORRECAOI         VALORALTERADO VARCHAR2(1500)             Valor da alteração            OPERACIONAL                        —
PCCARTACORRECAOI       NUMITEMALTERADO    VARCHAR2(2)       Indice do item alterado.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*