# 📊 Tabela: PCFORNECCONTATO

### Estrutura de Colunas e Restrições

         Tabela           Coluna   Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORNECCONTATO CODFORNECCONTATO    NUMBER(6,0)     Codigo contato.    CHAVE PRIMÁRIA (PK)                        —
PCFORNECCONTATO        CODFORNEC    NUMBER(6,0)  Codigo fornecedor. CHAVE ESTRANGEIRA (FK)                   PCFORNEC
PCFORNECCONTATO             NOME   VARCHAR2(40)               Nome.            OPERACIONAL                        —
PCFORNECCONTATO         ENDERECO   VARCHAR2(23)           Endereço.            OPERACIONAL                        —
PCFORNECCONTATO           BAIRRO   VARCHAR2(13)             Bairro.            OPERACIONAL                        —
PCFORNECCONTATO        CODCIDADE    NUMBER(6,0)             Cidade. CHAVE ESTRANGEIRA (FK)                   PCCIDADE
PCFORNECCONTATO              CEP    NUMBER(8,0)                Cep.            OPERACIONAL                        —
PCFORNECCONTATO    DTANIVERSARIO           DATE   Data aniversario.            OPERACIONAL                        —
PCFORNECCONTATO            EMAIL  VARCHAR2(100)              Email.            OPERACIONAL                        —
PCFORNECCONTATO         NEXTELID   VARCHAR2(18)    Telefone nextel.            OPERACIONAL                        —
PCFORNECCONTATO              FAX   VARCHAR2(20)                Fax.            OPERACIONAL                        —
PCFORNECCONTATO          CELULAR   VARCHAR2(20)            Celular.            OPERACIONAL                        —
PCFORNECCONTATO         TELEFONE   VARCHAR2(20)           Telefone.            OPERACIONAL                        —
PCFORNECCONTATO      CARGOFUNCAO   VARCHAR2(40)       Cargo função.            OPERACIONAL                        —
PCFORNECCONTATO       OBSERVACAO VARCHAR2(2000)         Observação.            OPERACIONAL                        —
PCFORNECCONTATO      DTALTERACAO           DATE     Data alteração.            OPERACIONAL                        —
PCFORNECCONTATO       DTCADASTRO           DATE      Data cadastro.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*