# 📊 Tabela: PCLICITDOCUMENTOS

### Estrutura de Colunas e Restrições

           Tabela              Coluna  Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLICITDOCUMENTOS        CODDOCUMENTO  NUMBER(12,0)             Codigo Do Documento    CHAVE PRIMÁRIA (PK)                        —
PCLICITDOCUMENTOS           DESCRICAO VARCHAR2(200)          Descrição do documento            OPERACIONAL                        —
PCLICITDOCUMENTOS    CODTIPODOCUMENTO   NUMBER(6,0)     Codigo do tipo de documento            OPERACIONAL                        —
PCLICITDOCUMENTOS           CODFILIAL   VARCHAR2(2)                Codigo da filial            OPERACIONAL                        —
PCLICITDOCUMENTOS              CODCLI   NUMBER(6,0)               Codigo do cliente            OPERACIONAL                        —
PCLICITDOCUMENTOS           CODFORNEC   NUMBER(6,0)            Codigo do fornecedor            OPERACIONAL                        —
PCLICITDOCUMENTOS             CODPROD  NUMBER(10,0)               Codigo do produto            OPERACIONAL                        —
PCLICITDOCUMENTOS           CODEDITAL   NUMBER(9,0)                Codigo do edital            OPERACIONAL                        —
PCLICITDOCUMENTOS           PROTOCOLO VARCHAR2(200)          Protoloco do documento            OPERACIONAL                        —
PCLICITDOCUMENTOS            RETIRADA          DATE           Retirada do documento            OPERACIONAL                        —
PCLICITDOCUMENTOS             EMISSAO          DATE            Emissão do documento            OPERACIONAL                        —
PCLICITDOCUMENTOS            VALIDADE          DATE            Validade do documnto            OPERACIONAL                        —
PCLICITDOCUMENTOS              COPIAS   NUMBER(6,0)            Copias do documentos            OPERACIONAL                        —
PCLICITDOCUMENTOS          DIAS_AVISO   NUMBER(4,0)     Dias de aviso pro documento            OPERACIONAL                        —
PCLICITDOCUMENTOS          OBSERVACAO VARCHAR2(250)         Observação do documento            OPERACIONAL                        —
PCLICITDOCUMENTOS          DESATIVADO   VARCHAR2(1)        Desativação do documento            OPERACIONAL                        —
PCLICITDOCUMENTOS    DTULTDESATIVACAO          DATE      Data da ultima desativação            OPERACIONAL                        —
PCLICITDOCUMENTOS CODLICITGRUPOFORNEC   NUMBER(3,0) Codigo do grupo de fornecedores            OPERACIONAL                        —
PCLICITDOCUMENTOS         RESPONSAVEL   NUMBER(8,0)      Responsavel pelo documento            OPERACIONAL                        —
PCLICITDOCUMENTOS           CODPERFIL   NUMBER(6,0) Perfil do usuario pro documento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*