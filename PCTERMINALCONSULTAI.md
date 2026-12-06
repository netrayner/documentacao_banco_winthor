# 📊 Tabela: PCTERMINALCONSULTAI

### Estrutura de Colunas e Restrições

             Tabela       Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTERMINALCONSULTAI   ENDERECOIP VARCHAR2(15)                Endereço ip do terminal.            OPERACIONAL                        —
PCTERMINALCONSULTAI    DESCRICAO VARCHAR2(60)      Descrição do terminal de consulta.            OPERACIONAL                        —
PCTERMINALCONSULTAI TIPOAPARELHO VARCHAR2(30)                      Tipo de aparelho .            OPERACIONAL                        —
PCTERMINALCONSULTAI    CODFILIAL  VARCHAR2(2)                       Código da filial.            OPERACIONAL                        —
PCTERMINALCONSULTAI    NUMREGIAO  NUMBER(4,0)                       Número da região.            OPERACIONAL                        —
PCTERMINALCONSULTAI  COLUNAPRECO  NUMBER(1,0) Coluna de preço utilizada pelo terminal            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*