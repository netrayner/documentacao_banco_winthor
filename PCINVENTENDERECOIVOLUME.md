# 📊 Tabela: PCINVENTENDERECOIVOLUME

### Estrutura de Colunas e Restrições

                 Tabela      Coluna Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINVENTENDERECOIVOLUME    INVENTOS  NUMBER(8,0) Ordem de serviço do inventário.            OPERACIONAL                        —
PCINVENTENDERECOIVOLUME CODENDERECO  NUMBER(8,0)             Código do endereço.            OPERACIONAL                        —
PCINVENTENDERECOIVOLUME     CODPROD  NUMBER(8,0)              Código do produto.            OPERACIONAL                        —
PCINVENTENDERECOIVOLUME     NUMLOTE VARCHAR2(15)                 Número do lote.            OPERACIONAL                        —
PCINVENTENDERECOIVOLUME    CONTAGEM  NUMBER(2,0)                 Contagem da OS.            OPERACIONAL                        —
PCINVENTENDERECOIVOLUME  DTVALIDADE         DATE            Validade do produto.            OPERACIONAL                        —
PCINVENTENDERECOIVOLUME   SEQUENCIA  NUMBER(6,0)          Sequencia do checkout.            OPERACIONAL                        —
PCINVENTENDERECOIVOLUME          QT NUMBER(18,6)           Quantidade informada.            OPERACIONAL                        —
PCINVENTENDERECOIVOLUME  CONFIRMADO      CHAR(1)               Confirmado na OS.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*