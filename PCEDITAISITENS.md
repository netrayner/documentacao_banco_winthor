# 📊 Tabela: PCEDITAISITENS

### Estrutura de Colunas e Restrições

        Tabela                  Coluna   Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEDITAISITENS               CODEDITAL    NUMBER(9,0)              Código edital.    CHAVE PRIMÁRIA (PK)                        —
PCEDITAISITENS                 CODPROD    NUMBER(9,0)             Código produto.            OPERACIONAL                        —
PCEDITAISITENS      DESCRICAO_AUXILIAR VARCHAR2(4000)         Descrição auxiliar.            OPERACIONAL                        —
PCEDITAISITENS                    LOTE   VARCHAR2(10)                       Lote.    CHAVE PRIMÁRIA (PK)                        —
PCEDITAISITENS             NUMERO_ITEM    NUMBER(9,0)             Numero do Item.    CHAVE PRIMÁRIA (PK)                        —
PCEDITAISITENS              QUANTIDADE   NUMBER(10,0)                 Quantidade.            OPERACIONAL                        —
PCEDITAISITENS TIPO_DESCRICAO_AUXILIAR        CHAR(1) Tipo da descrição auxiliar.            OPERACIONAL                        —
PCEDITAISITENS              CODUNIDADE    VARCHAR2(2)             Código unidade.            OPERACIONAL                        —
PCEDITAISITENS                UTILIZAR        CHAR(1)                   Utilizar.            OPERACIONAL                        —
PCEDITAISITENS                CODMARCA    NUMBER(8,0)               Código Marca.            OPERACIONAL                        —
PCEDITAISITENS         UNIDADEPROPOSTA    VARCHAR2(3)            Unidade Proposta            OPERACIONAL                        —
PCEDITAISITENS          FATORCONVERSAO  NUMBER(30,16)             Fator Conversão            OPERACIONAL                        —
PCEDITAISITENS    LICITUSARDESONERAICM    VARCHAR2(1)  Licit Usar Desoneração ICM            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*