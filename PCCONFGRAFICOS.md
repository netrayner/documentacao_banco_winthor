# 📊 Tabela: PCCONFGRAFICOS

### Estrutura de Colunas e Restrições

        Tabela    Coluna  Tipo/Tamanho   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFGRAFICOS    CODIGO   NUMBER(9,0)     Código do grafico            OPERACIONAL                        —
PCCONFGRAFICOS DESCRICAO VARCHAR2(100)  Descrição do grafico            OPERACIONAL                        —
PCCONFGRAFICOS CABECALHO VARCHAR2(100) Cabeçalho para rotina            OPERACIONAL                        —
PCCONFGRAFICOS    EIXO_X VARCHAR2(100)       campo de eixo x            OPERACIONAL                        —
PCCONFGRAFICOS    EIXO_Y VARCHAR2(100)       campo de eixo y            OPERACIONAL                        —
PCCONFGRAFICOS USER_CONF   NUMBER(9,0)               usuario            OPERACIONAL                        —
PCCONFGRAFICOS      DATA          DATE        data alteração            OPERACIONAL                        —
PCCONFGRAFICOS     ATIVO   VARCHAR2(1)                status            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*