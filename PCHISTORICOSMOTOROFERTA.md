# 📊 Tabela: PCHISTORICOSMOTOROFERTA

### Estrutura de Colunas e Restrições

                 Tabela           Coluna Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTORICOSMOTOROFERTA        NUMPEDECF NUMBER(10,0)               Código do pedido    CHAVE PRIMÁRIA (PK)                        —
PCHISTORICOSMOTOROFERTA         NUMCAIXA  NUMBER(4,0)                Número do caixa    CHAVE PRIMÁRIA (PK)                        —
PCHISTORICOSMOTOROFERTA             DATA         DATE                 Data histórico            OPERACIONAL                        —
PCHISTORICOSMOTOROFERTA DADOSMOTOROFERTA         CLOB       Dados do motor de oferta            OPERACIONAL                        —
PCHISTORICOSMOTOROFERTA        EXPORTADO  VARCHAR2(1) Define se foi exportado ou não            OPERACIONAL                        —
PCHISTORICOSMOTOROFERTA    NUMTRANSVENDA NUMBER(10,0)                            Sem descrição            OPERACIONAL                        —
PCHISTORICOSMOTOROFERTA       DADOSENVIO         CLOB                            Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*