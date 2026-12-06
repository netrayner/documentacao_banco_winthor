# 📊 Tabela: PCUSURCLI

### Estrutura de Colunas e Restrições

   Tabela        Coluna Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCUSURCLI       CODUSUR  NUMBER(4,0)                                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCUSURCLI        CODCLI  NUMBER(6,0)                                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCUSURCLI      TIPOOPER  VARCHAR2(1)                                          Sem descrição            OPERACIONAL                        —
PCUSURCLI CODUSURPADRAO  NUMBER(6,0) Indica o Código do RCA padrão(iniciar venda)            OPERACIONAL                        —
PCUSURCLI       ENVIAFV  VARCHAR2(1)          Limitar envio de informações par FV            OPERACIONAL                        —
PCUSURCLI    DTMXSALTER         DATE                                          Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*