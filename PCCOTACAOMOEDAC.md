# 📊 Tabela: PCCOTACAOMOEDAC

### Estrutura de Colunas e Restrições

         Tabela        Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOTACAOMOEDAC        CODIGO  NUMBER(6,0)                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTACAOMOEDAC         MOEDA VARCHAR2(40)                          Sem descrição            OPERACIONAL                        —
PCCOTACAOMOEDAC          PAIS VARCHAR2(40)                          Sem descrição            OPERACIONAL                        —
PCCOTACAOMOEDAC       SIMBOLO VARCHAR2(10)  Símbolo da moeda. Ex.: US$.            OPERACIONAL                        —
PCCOTACAOMOEDAC   CODSISCOMEX NUMBER(10,0)    Código SISCOMEX da Moeda.            OPERACIONAL                        —
PCCOTACAOMOEDAC       CODPAIS  NUMBER(6,0)               Código do Pais            OPERACIONAL                        —
PCCOTACAOMOEDAC    DTEXCLUSAO         DATE             Data da Exclusão            OPERACIONAL                        —
PCCOTACAOMOEDAC TIPOCONVERSAO  VARCHAR2(1)            Tipo de Conversão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*