# 📊 Tabela: PCFORNECAVALIAC

### Estrutura de Colunas e Restrições

         Tabela       Coluna  Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORNECAVALIAC CODAVALIACAO  NUMBER(10,0)     Indica o código da avaliação.    CHAVE PRIMÁRIA (PK)                        —
PCFORNECAVALIAC    CODFORNEC   NUMBER(6,0)   Indica o código do fornencedor.            OPERACIONAL                        —
PCFORNECAVALIAC      CODFUNC   NUMBER(6,0)     Indica o código do avaliador.            OPERACIONAL                        —
PCFORNECAVALIAC  DTAVALIACAO          DATE       Indica a data da avaliação.            OPERACIONAL                        —
PCFORNECAVALIAC     DTCOMPRA          DATE Indica a data da compra avaliada.            OPERACIONAL                        —
PCFORNECAVALIAC          OBS VARCHAR2(255) Indica a observação da avaliação.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*