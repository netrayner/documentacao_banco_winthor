# 📊 Tabela: PCSERVICOCONSUM

### Estrutura de Colunas e Restrições

         Tabela                Coluna  Tipo/Tamanho   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSERVICOCONSUM                 NUMOS   NUMBER(6,0)           Número O.S.            OPERACIONAL                        —
PCSERVICOCONSUM                CLIENT  VARCHAR2(40)              Cliente.            OPERACIONAL                        —
PCSERVICOCONSUM                CGCENT  VARCHAR2(18)          CGC Cliente.            OPERACIONAL                        —
PCSERVICOCONSUM              ENDERENT  VARCHAR2(40)  Endereço de entrega.            OPERACIONAL                        —
PCSERVICOCONSUM             BAIRROENT  VARCHAR2(40)    Bairro de entrega.            OPERACIONAL                        —
PCSERVICOCONSUM                TELENT  VARCHAR2(13)  Telefone de entrega.            OPERACIONAL                        —
PCSERVICOCONSUM              MUNICENT  VARCHAR2(15) Município de entrega.            OPERACIONAL                        —
PCSERVICOCONSUM                ESTENT   VARCHAR2(2)    Estado de entrega.            OPERACIONAL                        —
PCSERVICOCONSUM                CEPENT   VARCHAR2(9)       Cep de entrega.            OPERACIONAL                        —
PCSERVICOCONSUM                 IEENT  VARCHAR2(15)   Inscrição estadual.            OPERACIONAL                        —
PCSERVICOCONSUM                CTLFAX  VARCHAR2(15)                  Fax.            OPERACIONAL                        —
PCSERVICOCONSUM              CTLEMAIL VARCHAR2(100)               E-Mail.            OPERACIONAL                        —
PCSERVICOCONSUM                   OBS VARCHAR2(100)           Observação.            OPERACIONAL                        —
PCSERVICOCONSUM           NOMECONTATO  VARCHAR2(40)         Nome contato.            OPERACIONAL                        —
PCSERVICOCONSUM       TELEFONECONTATO  VARCHAR2(13)  Telefone de contato.            OPERACIONAL                        —
PCSERVICOCONSUM            OBSCONTATO  VARCHAR2(75)   Observação contato.            OPERACIONAL                        —
PCSERVICOCONSUM             CODCIDADE   NUMBER(6,0)     Código da cidade.            OPERACIONAL                        —
PCSERVICOCONSUM   DTEXPORTACAOSERVINT          DATE   Data de exportação.            OPERACIONAL                        —
PCSERVICOCONSUM      EXPORTADOSERVINT   VARCHAR2(1)                   Sem descrição            OPERACIONAL                        —
PCSERVICOCONSUM    IMPORTADOSERVPRINC   VARCHAR2(1)                   Sem descrição            OPERACIONAL                        —
PCSERVICOCONSUM DTIMPORTACAOSERVPRINC          DATE                   Sem descrição            OPERACIONAL                        —
PCSERVICOCONSUM                 EMAIL VARCHAR2(100)               E-Mail.            OPERACIONAL                        —
PCSERVICOCONSUM                LBLFAX  VARCHAR2(15)                  Fax.            OPERACIONAL                        —
PCSERVICOCONSUM              LBLEMAIL VARCHAR2(100)               E-Mail.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*