# 📊 Tabela: PCRISCOACONDICIONAMENTO

### Estrutura de Colunas e Restrições

                 Tabela         Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRISCOACONDICIONAMENTO        CODTIPO   VARCHAR2(4)                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCRISCOACONDICIONAMENTO       MENSAGEM VARCHAR2(200)                          Sem descrição            OPERACIONAL                        —
PCRISCOACONDICIONAMENTO         CODONU   VARCHAR2(6)         Indica o código ONU.            OPERACIONAL                        —
PCRISCOACONDICIONAMENTO     GRUPORISCO   VARCHAR2(6)     Indica o grupo de risco.            OPERACIONAL                        —
PCRISCOACONDICIONAMENTO GRUPOEMBALAGEM   VARCHAR2(6) Indica o grupo de embalagem.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*