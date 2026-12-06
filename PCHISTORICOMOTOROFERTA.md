# 📊 Tabela: PCHISTORICOMOTOROFERTA

### Estrutura de Colunas e Restrições

                Tabela           Coluna Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTORICOMOTOROFERTA        NUMPEDECF NUMBER(10,0)            Numero do Pedido gerado pelo caixa    CHAVE PRIMÁRIA (PK)                        —
PCHISTORICOMOTOROFERTA         NUMCAIXA  NUMBER(4,0)                               Numero do caixa    CHAVE PRIMÁRIA (PK)                        —
PCHISTORICOMOTOROFERTA             DATA  NUMBER(8,0)     Data do pedido enviado ao motor de oferta            OPERACIONAL                        —
PCHISTORICOMOTOROFERTA DADOSMOTOROFERTA         CLOB Armazena o Json de retorno do motor de oferta            OPERACIONAL                        —
PCHISTORICOMOTOROFERTA        EXPORTADO  VARCHAR2(1)                       Enviado para o servidor            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*