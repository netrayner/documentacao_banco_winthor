# 📊 Tabela: PCMAQUINATINTA

> **Descrição (Oracle):** Tabela de Máquinas do Fabricante de Tintas.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMAQUINA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DESCMAQUINATINTA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TIPOMAQUINA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | CADASTRO DO DEPARTAMENTO DA MAQUINA DE TINTA | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | CADASTRO DA SEÇÃO DA MAQUINA DE TINTA | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | CADASTRO DO FORNECEDOR DA MAQUINA DE TINTA | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | CADASTRO DA CATEGORIA DA MAQUINA DE TINTA | OPERACIONAL | — |
| DESCONSIDERARPIGMENTOS | VARCHAR2(1) | DESCONSIDERAR PREÇO DOS PIGMENTOS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
