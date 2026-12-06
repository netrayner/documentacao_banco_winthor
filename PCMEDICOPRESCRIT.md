# 📊 Tabela: PCMEDICOPRESCRIT

### Estrutura de Colunas e Restrições

          Tabela            Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMEDICOPRESCRIT CODMEDICOPRESCRIT   NUMBER(6,0) Código do Médico Prescritor.    CHAVE PRIMÁRIA (PK)                        —
PCMEDICOPRESCRIT              NOME  VARCHAR2(40)              Nome do Médico.            OPERACIONAL                        —
PCMEDICOPRESCRIT            NUMCRM  VARCHAR2(14)               Número do CRM.            OPERACIONAL                        —
PCMEDICOPRESCRIT          ENDERECO  VARCHAR2(70)                    Endereço.            OPERACIONAL                        —
PCMEDICOPRESCRIT       COMPLEMENTO  VARCHAR2(20)                 Complemento.            OPERACIONAL                        —
PCMEDICOPRESCRIT               CEP   VARCHAR2(9)                         CEP.            OPERACIONAL                        —
PCMEDICOPRESCRIT            CIDADE  VARCHAR2(30)                      Cidade.            OPERACIONAL                        —
PCMEDICOPRESCRIT                UF   VARCHAR2(2)                          UF.            OPERACIONAL                        —
PCMEDICOPRESCRIT          TELEFONE  VARCHAR2(20)                    Telefone.            OPERACIONAL                        —
PCMEDICOPRESCRIT               FAX  VARCHAR2(20)                         Fax.            OPERACIONAL                        —
PCMEDICOPRESCRIT           DATACAD          DATE               Data Cadastro.            OPERACIONAL                        —
PCMEDICOPRESCRIT             EMAIL VARCHAR2(100)                      E-mail.            OPERACIONAL                        —
PCMEDICOPRESCRIT               URL  VARCHAR2(80)                Endereço WEB.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*