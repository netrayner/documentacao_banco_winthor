# 📊 Tabela: PCAUDITORIA

### Estrutura de Colunas e Restrições

     Tabela            Coluna Tipo/Tamanho                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAUDITORIA      NUMAUDITORIA  NUMBER(8,0)                Indica o número auditoria por veículo.    CHAVE PRIMÁRIA (PK)                        —
PCAUDITORIA        DTCADASTRO         DATE                           Indiaca a data de cadastro.            OPERACIONAL                        —
PCAUDITORIA      DTFINALIZADA         DATE                         Indica a data de finalização.            OPERACIONAL                        —
PCAUDITORIA        CODVEICULO  NUMBER(4,0)                           Indica o código do veículo.            OPERACIONAL                        —
PCAUDITORIA CODFUNCFINALIZADA  NUMBER(8,0) Indica o código usuário responsável pela finalização.            OPERACIONAL                        —
PCAUDITORIA       DIVERGENCIA  VARCHAR2(1)            Indica data de finalizada com divergência.            OPERACIONAL                        —
PCAUDITORIA            QTCONF NUMBER(18,4)                              Produtos com Divergencia            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*