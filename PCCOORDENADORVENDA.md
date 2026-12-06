# 📊 Tabela: PCCOORDENADORVENDA

### Estrutura de Colunas e Restrições

            Tabela     Coluna Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOORDENADORVENDA     CODIGO NUMBER(10,0)   Indica o código do coordenador de venda.            OPERACIONAL                        —
PCCOORDENADORVENDA     PERCOM  NUMBER(8,4)           Indica o percentual de comissão.            OPERACIONAL                        —
PCCOORDENADORVENDA       NOME VARCHAR2(60)                 Indica o nome coordenador.            OPERACIONAL                        —
PCCOORDENADORVENDA CODGERENTE  NUMBER(4,0) Indica o código do gerente do coordenador.            OPERACIONAL                        —
PCCOORDENADORVENDA    CODUSUR  NUMBER(4,0)                              Código do RCA            OPERACIONAL                        —
PCCOORDENADORVENDA DTMXSALTER         DATE                                        Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*