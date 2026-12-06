# 📊 Tabela: PCPRODUTOCERTIFIC

### Estrutura de Colunas e Restrições

           Tabela          Coluna  Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTOCERTIFIC CODPRODCERTIFIC  NUMBER(12,0) Indentificador do registro            OPERACIONAL                        —
PCPRODUTOCERTIFIC       CODFILIAL   VARCHAR2(2)           Código da filial            OPERACIONAL                        —
PCPRODUTOCERTIFIC         CODPROD   NUMBER(6,0)          Código do produto            OPERACIONAL                        —
PCPRODUTOCERTIFIC         NUMLOTE  VARCHAR2(15)             Número do lote            OPERACIONAL                        —
PCPRODUTOCERTIFIC         ARQUIVO VARCHAR2(400)     Caminho do certificado            OPERACIONAL                        —
PCPRODUTOCERTIFIC     DTALTERACAO          DATE          Data de alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*