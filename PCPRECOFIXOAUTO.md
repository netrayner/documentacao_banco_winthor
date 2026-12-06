# 📊 Tabela: PCPRECOFIXOAUTO

### Estrutura de Colunas e Restrições

         Tabela            Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRECOFIXOAUTO            CODIGO  NUMBER(6,0)                       Código    CHAVE PRIMÁRIA (PK)                        —
PCPRECOFIXOAUTO          DTINICIO         DATE                 Data inicial            OPERACIONAL                        —
PCPRECOFIXOAUTO             DTFIM         DATE                   Data final            OPERACIONAL                        —
PCPRECOFIXOAUTO      TIPOPOLITICA  VARCHAR2(1)                Tipo política            OPERACIONAL                        —
PCPRECOFIXOAUTO         CODFILIAL  VARCHAR2(2)                Código Filial            OPERACIONAL                        —
PCPRECOFIXOAUTO           CODPROD  NUMBER(6,0)            Código do produto            OPERACIONAL                        —
PCPRECOFIXOAUTO        CODTIPOCLI NUMBER(10,0)    Código do tipo de cliente            OPERACIONAL                        —
PCPRECOFIXOAUTO            CODCLI  NUMBER(6,0)            Código do Cliente            OPERACIONAL                        —
PCPRECOFIXOAUTO         PRECOFIXO NUMBER(18,6)                   Preço Fixo            OPERACIONAL                        —
PCPRECOFIXOAUTO      PERCCOMISSAO  NUMBER(6,2)       Percentual de Comissão            OPERACIONAL                        —
PCPRECOFIXOAUTO QTINICIOINTERVALO NUMBER(10,0) Quantidade intervalo inicial            OPERACIONAL                        —
PCPRECOFIXOAUTO    QTFIMINTERVALO NUMBER(10,0)   Quantidade intervalo final            OPERACIONAL                        —
PCPRECOFIXOAUTO          QTOFERTA NUMBER(10,0)         Quantidade da Oferta            OPERACIONAL                        —
PCPRECOFIXOAUTO          DTCANCEL         DATE         Data de Cancelamento            OPERACIONAL                        —
PCPRECOFIXOAUTO          QTMINIMA NUMBER(10,0)            Quantidade mínima            OPERACIONAL                        —
PCPRECOFIXOAUTO          MULTIPLO NUMBER(10,0)                      Mutiplo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*