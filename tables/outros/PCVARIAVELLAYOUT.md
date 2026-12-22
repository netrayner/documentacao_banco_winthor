# 📊 Tabela: PCVARIAVELLAYOUT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código identificador | CHAVE PRIMÁRIA (PK) | — |
| CODVARIAVEL | NUMBER(10,0) | Nome da variável | CHAVE ESTRANGEIRA (FK) | [PCVARIAVELBOLETO](../financeiro/PCVARIAVELBOLETO.md) |
| CODLAYOUT | NUMBER(10,0) | Código na tabela PCLAYOUTBOLETO | CHAVE ESTRANGEIRA (FK) | [PCLAYOUTBOLETO](../financeiro/PCLAYOUTBOLETO.md) |
| POSICAOINICIAL | NUMBER(4,0) | Posição inicial da variável no layout | OPERACIONAL | — |
| POSICAOFINAL | NUMBER(4,0) | Posição final da variável no layout | OPERACIONAL | — |
| DIGITOVERIFICADOR | CHAR(1) | Informa se variável é digito verificador no layout ou não | OPERACIONAL | — |
| TIPO | VARCHAR2(2) | Tipo da variável no layout: P(POSICAO), BC(Banco Correspondente), LD(Linha digitavel) | OPERACIONAL | — |
| VALOR | VARCHAR2(50) | Valor fixo da variável | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
