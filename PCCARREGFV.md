# 📊 Tabela: PCCARREGFV

### Estrutura de Colunas e Restrições

    Tabela        Coluna   Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCARREGFV       CODUSUR    NUMBER(4,0)                    Código do RCA            OPERACIONAL                        —
PCCARREGFV   NUMCARMANIF    NUMBER(8,0) Número do carregamento manifesto            OPERACIONAL                        —
PCCARREGFV     IMPORTADO    NUMBER(1,0)               Status do registro            OPERACIONAL                        —
PCCARREGFV OBSERVACAO_PC VARCHAR2(4000)               Observações gerais            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*