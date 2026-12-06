# 📊 Tabela: PCLICENCAHASH

### Estrutura de Colunas e Restrições

       Tabela        Coluna Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLICENCAHASH       LICENCA VARCHAR2(32)        Hash da tabela PCLICENCA            OPERACIONAL                        —
PCLICENCAHASH       PRODUTO VARCHAR2(32) Hash da tabela PCLICENCAPRODUTO            OPERACIONAL                        —
PCLICENCAHASH LICENCAPERFIL VARCHAR2(32)  Hash da tabela PCLICENCAROTINA            OPERACIONAL                        —
PCLICENCAHASH       USUARIO VARCHAR2(32) Hash da tabela PCUSUARIOLICENCA            OPERACIONAL                        —
PCLICENCAHASH        SESSAO VARCHAR2(32)  Hash da tabela PCUSUARIOSESSAO            OPERACIONAL                        —
PCLICENCAHASH          HASH VARCHAR2(32)    Hash da tabela PCLICENCAHASH            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*