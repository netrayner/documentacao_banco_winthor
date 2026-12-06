# 📊 Tabela: PCRECURSOPRODUCAO

### Estrutura de Colunas e Restrições

           Tabela         Coluna  Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRECURSOPRODUCAO      CODFILIAL   VARCHAR2(2)                  Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCRECURSOPRODUCAO      IDRECURSO  NUMBER(10,0) Identificação (Código) do recurso    CHAVE PRIMÁRIA (PK)                        —
PCRECURSOPRODUCAO           TIPO   VARCHAR2(1)   Tipo de Recurso (Máquina/Homem)            OPERACIONAL                        —
PCRECURSOPRODUCAO      DESCRICAO  VARCHAR2(40)              Descrição do Recurso            OPERACIONAL                        —
PCRECURSOPRODUCAO      CUSTOHORA  NUMBER(18,6)         Custo por hora do recurso            OPERACIONAL                        —
PCRECURSOPRODUCAO CAPACIDADEHORA  NUMBER(18,6)   Capacidade Produtiva do Recurso            OPERACIONAL                        —
PCRECURSOPRODUCAO       SITUACAO   VARCHAR2(1)     Situação cadastral do recurso            OPERACIONAL                        —
PCRECURSOPRODUCAO            OBS VARCHAR2(200)         Observação para o recurso            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*