# 📊 Tabela: PCCARREGAGRUP

### Estrutura de Colunas e Restrições

       Tabela           Coluna  Tipo/Tamanho   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCARREGAGRUP           NUMCAR  NUMBER(10,0)  Número carregamento.    CHAVE PRIMÁRIA (PK)                        —
PCCARREGAGRUP          CODPROD   NUMBER(6,0)       Código produto.    CHAVE PRIMÁRIA (PK)                        —
PCCARREGAGRUP        TIPOAGRUP  VARCHAR2(10)     Tipo agrupamento.    CHAVE PRIMÁRIA (PK)                        —
PCCARREGAGRUP         CODAGRUP VARCHAR2(100)   Código agrupamento.    CHAVE PRIMÁRIA (PK)                        —
PCCARREGAGRUP               QT  NUMBER(20,6)           Quantidade.            OPERACIONAL                        —
PCCARREGAGRUP       QTSEPARADA  NUMBER(20,6)  Quantidade separada.            OPERACIONAL                        —
PCCARREGAGRUP      CODFUNCCONF   NUMBER(8,0)    Código conferente.            OPERACIONAL                        —
PCCARREGAGRUP CODFUNCSEPARADOR   NUMBER(8,0)     Código separador.            OPERACIONAL                        —
PCCARREGAGRUP CODFUNCEMBALADOR   NUMBER(8,0)     Código embalador.            OPERACIONAL                        —
PCCARREGAGRUP DTINICIOCHECKOUT          DATE Data início checkout.            OPERACIONAL                        —
PCCARREGAGRUP    DTFIMCHECKOUT          DATE    Data fim checkout.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*