# 📊 Tabela: PCAGENDAREPOSICAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCD | VARCHAR2(2) | Filial de Origem (CD) | OPERACIONAL | — |
| CODLOJA | VARCHAR2(2) | Filial de Destino (Loja) | OPERACIONAL | — |
| TIPOEVENTO | VARCHAR2(2) | Tipo de Evento - [1-Sub-Categoria; 2-Categoria; 3-Seção; 4-Departamento] | OPERACIONAL | — |
| CODEVENTO | VARCHAR2(6) | Código do Evento que dependerá o Tipo de Evento selecionado. | OPERACIONAL | — |
| SEGUNDA | VARCHAR2(1) | Informa se haverá reposicao de produto na segunda-feira. (S)im - (N)ao - Default = Não | OPERACIONAL | — |
| TERCA | VARCHAR2(1) | Informa se haverá reposicao de produto na terça-feira. (S)im - (N)ao - Default = Não | OPERACIONAL | — |
| QUARTA | VARCHAR2(1) | Informa se haverá reposicao de produto na quarta-feira. (S)im - (N)ao - Default = Não | OPERACIONAL | — |
| QUINTA | VARCHAR2(1) | Informa se haverá reposicao de produto na quinta-feira. (S)im - (N)ao - Default = Não | OPERACIONAL | — |
| SEXTA | VARCHAR2(1) | Informa se haverá reposicao de produto na sexta-feira. (S)im - (N)ao - Default = Não | OPERACIONAL | — |
| SABADO | VARCHAR2(1) | Informa se haverá reposicao de produto no sábado. (S)im - (N)ao - Default = Não | OPERACIONAL | — |
| DOMINGO | VARCHAR2(1) | Informa se haverá reposicao de produto no domingo. (S)im - (N)ao - Default = Não | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
