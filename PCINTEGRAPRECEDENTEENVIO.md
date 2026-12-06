# 📊 Tabela: PCINTEGRAPRECEDENTEENVIO

### Estrutura de Colunas e Restrições

                  Tabela        Coluna  Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRAPRECEDENTEENVIO     IDINTERNO VARCHAR2(100) Armazeno o código da integração precedente    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRAPRECEDENTEENVIO IDROTASERVICO  NUMBER(10,0)  Campo para vincular com o rota precedente    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRAPRECEDENTEENVIO    DTULTALTER          DATE                   Data de última alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*