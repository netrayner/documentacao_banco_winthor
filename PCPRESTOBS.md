# 📊 Tabela: PCPRESTOBS

### Estrutura de Colunas e Restrições

    Tabela        Coluna   Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRESTOBS NUMTRANSVENDA   NUMBER(10,0)         Número da transação de venda.    CHAVE PRIMÁRIA (PK)                        —
PCPRESTOBS         PREST    VARCHAR2(2)                    Parcela do título.    CHAVE PRIMÁRIA (PK)                        —
PCPRESTOBS     PENDENCIA    VARCHAR2(1)                 Título tem pendência?            OPERACIONAL                        —
PCPRESTOBS     OBSACERTO VARCHAR2(2000)                Observações de acerto.            OPERACIONAL                        —
PCPRESTOBS     OBSGERAIS VARCHAR2(2000) Observações Cadastradas pelo Usuário.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*