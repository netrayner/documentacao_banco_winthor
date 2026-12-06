# 📊 Tabela: PCINTEGRACAOWTAI

### Estrutura de Colunas e Restrições

          Tabela                 Coluna Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOWTAI           IDINTEGRACAO       NUMBER               Código da integração vinculada            OPERACIONAL                        —
PCINTEGRACAOWTAI              PARAMETRO VARCHAR2(80)               Parametro na api de integraçao            OPERACIONAL                        —
PCINTEGRACAOWTAI PARAMETROCRIPTOGRAFADO VARCHAR2(80) Responsável se o campo vai ser criptografado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*