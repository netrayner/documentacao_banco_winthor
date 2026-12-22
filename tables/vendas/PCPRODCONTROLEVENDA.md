# 📊 Tabela: PCPRODCONTROLEVENDA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do Produto | CHAVE PRIMÁRIA (PK) | — |
| CODTIPOCONTROLEVENDA | NUMBER(3,0) | Código do Tipo de Controle de Venda | CHAVE PRIMÁRIA (PK) | — |
| QTLIMISENCAOPFMES | NUMBER(16,3) | Qt. Limite Isenção Pessoa Fisica Mês. | OPERACIONAL | — |
| QTLIMISENCAOPJMES | NUMBER(16,3) | Qt. Limite Isenção Pessoa Juridica Mês. | OPERACIONAL | — |
| QTLIMISENCAODISTRIBMES | NUMBER(16,3) | Qt. Limite Isenção Distribuidor | OPERACIONAL | — |
| QTLIMPESOMES | NUMBER(16,3) | Peso limite autorizado por mês. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
