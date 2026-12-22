# 📊 Tabela: PCULTIMODIGITOVENDA

> **Descrição (Oracle):** Tabela para Cadastrar os últimos digitos que seram aceitos nos preços das embalagens

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DIGITOATUAL | NUMBER(1,0) | Este dígito será substituido pelo dígito novo nos preços das embalagens. | OPERACIONAL | — |
| DIGITONOVO | NUMBER(1,0) | Este dígito substituirá o dígito original nos preços das sembalagens. | OPERACIONAL | — |
| TIPOPROXDIGITO | VARCHAR2(2) | Este parâmetro é utilizado para informar se para chegar no novo dígito será incrementado ou decrementado o valor original, ou seja, o valor será alterado para mais ou para menos. | OPERACIONAL | — |
| CODFAIXA | NUMBER(6,0) | Codigo da faixa de arredondamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
