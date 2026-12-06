# 📊 Tabela: PCCONTRATOCOMODLOC

### Estrutura de Colunas e Restrições

            Tabela            Coluna  Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTRATOCOMODLOC       NUMCONTRATO   NUMBER(8,0)              Indica o número do contrato.    CHAVE PRIMÁRIA (PK)                        —
PCCONTRATOCOMODLOC        DTCADASTRO          DATE    Indica a data de cadastro do contrato.            OPERACIONAL                        —
PCCONTRATOCOMODLOC            CODCLI   NUMBER(6,0)               Indica o código do cliente.            OPERACIONAL                        —
PCCONTRATOCOMODLOC         CODFILIAL   VARCHAR2(2)                Indica o código da filial.            OPERACIONAL                        —
PCCONTRATOCOMODLOC     DTVIGENCIAINI          DATE        Indica a data inicial de vigência.            OPERACIONAL                        —
PCCONTRATOCOMODLOC     DTVIGENCIAFIN          DATE          Indica a data final de vigência.            OPERACIONAL                        —
PCCONTRATOCOMODLOC              TIPO   NUMBER(3,0)                Indica o tipo do contrato.            OPERACIONAL                        —
PCCONTRATOCOMODLOC               OBS VARCHAR2(300)          Infica a observação do contrato.            OPERACIONAL                        —
PCCONTRATOCOMODLOC DTVIGENCIAFINORIG          DATE Indica a data final de vigência original.            OPERACIONAL                        —
PCCONTRATOCOMODLOC            STATUS   VARCHAR2(1)           Status do Contrato de Comodato.            OPERACIONAL                        —
PCCONTRATOCOMODLOC           CODUSUR   NUMBER(4,0)                 Código do RCA do Contrato            OPERACIONAL                        —
PCCONTRATOCOMODLOC            CODRCA   NUMBER(8,0)                 Código do RCA do Contrato            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*