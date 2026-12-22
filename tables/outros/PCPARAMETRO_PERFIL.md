# 📊 Tabela: PCPARAMETRO_PERFIL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPERFIL | NUMBER(5,0) | Coluna que liga ao codigo do perfil | CHAVE PRIMÁRIA (PK) | [PCPERFIL](PCPERFIL.md) |
| CODDICIONARIOCONFIGURACAO | NUMBER | Coluna que liga ao codigo do dicionario da configuração | CHAVE PRIMÁRIA (PK) | [PCDICIONARIOCONFIGURACAO](PCDICIONARIOCONFIGURACAO.md) |
| PARAMETRO | VARCHAR2(100) | Nome do parametro cadastrado | OPERACIONAL | — |
| VALOR | VARCHAR2(250) | Valor dado atribuido ao parametro cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
