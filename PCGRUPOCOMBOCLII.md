# 📊 Tabela: PCGRUPOCOMBOCLII

### Estrutura de Colunas e Restrições

          Tabela            Coluna Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGRUPOCOMBOCLII            CODIGO NUMBER(10,0)                                         Codigo sequencial    CHAVE PRIMÁRIA (PK)                        —
PCGRUPOCOMBOCLII CODGRUPOCOMBOCLIC NUMBER(10,0)                           Código do cabeçalho da campanha            OPERACIONAL                        —
PCGRUPOCOMBOCLII    CODIGOCAMPANHA NUMBER(10,0)                                        Código da campanha            OPERACIONAL                        —
PCGRUPOCOMBOCLII           PERDESC NUMBER(18,6)                   %Desconto a ser concedido pela campanha            OPERACIONAL                        —
PCGRUPOCOMBOCLII                QT NUMBER(18,6) Quantidade a ser vendida do combo para validar a campanha            OPERACIONAL                        —
PCGRUPOCOMBOCLII        DTMXSALTER         DATE                                                       Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*