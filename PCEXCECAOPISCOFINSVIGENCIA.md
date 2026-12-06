# 📊 Tabela: PCEXCECAOPISCOFINSVIGENCIA

### Estrutura de Colunas e Restrições

                    Tabela           Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEXCECAOPISCOFINSVIGENCIA       CODEXCECAO  NUMBER(8,0)                          Código Exceção    CHAVE PRIMÁRIA (PK)                        —
PCEXCECAOPISCOFINSVIGENCIA CODTRIBPISCOFINS  NUMBER(4,0)               Código Tribut. PIS/COFINS            OPERACIONAL                        —
PCEXCECAOPISCOFINSVIGENCIA         DTINICIO         DATE               Data inicial de vingência    CHAVE PRIMÁRIA (PK)                        —
PCEXCECAOPISCOFINSVIGENCIA          DTFINAL         DATE                 Data final de vingência    CHAVE PRIMÁRIA (PK)                        —
PCEXCECAOPISCOFINSVIGENCIA             TIPO  VARCHAR2(2)                                 Tipo ST            OPERACIONAL                        —
PCEXCECAOPISCOFINSVIGENCIA            VALOR VARCHAR2(10)               Valor Excessão PIS/COFINS            OPERACIONAL                        —
PCEXCECAOPISCOFINSVIGENCIA    CODEXCFIGTRIB  NUMBER(4,0) C?digo da Exceção da Figura Tributária.            OPERACIONAL                        —
PCEXCECAOPISCOFINSVIGENCIA            TIPO2 VARCHAR2(10)                            Segundo Tipo            OPERACIONAL                        —
PCEXCECAOPISCOFINSVIGENCIA           VALOR2 VARCHAR2(10)                           Segundo Valor            OPERACIONAL                        —
PCEXCECAOPISCOFINSVIGENCIA            TIPO3 VARCHAR2(10)                           Terceiro Tipo            OPERACIONAL                        —
PCEXCECAOPISCOFINSVIGENCIA           VALOR3 VARCHAR2(10)                          Terceiro Valor            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*