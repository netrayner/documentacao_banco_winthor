# 📊 Tabela: PCSERASA_CONSULTAS

### Estrutura de Colunas e Restrições

            Tabela  Coluna Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSERASA_CONSULTAS      ID NUMBER(10,0) Código interno da consulta    CHAVE PRIMÁRIA (PK)                        —
PCSERASA_CONSULTAS    TIPO VARCHAR2(20)            Tipo do serviço            OPERACIONAL                        —
PCSERASA_CONSULTAS    DATA         DATE    Data/Hora da importação            OPERACIONAL                        —
PCSERASA_CONSULTAS  TIPOFJ  VARCHAR2(1)  Pessoa Física ou Jurídica            OPERACIONAL                        —
PCSERASA_CONSULTAS DOCPESQ VARCHAR2(15)                CPF ou CNPJ            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*