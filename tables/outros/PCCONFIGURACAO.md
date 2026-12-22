# 📊 Tabela: PCCONFIGURACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTIPOCONFIGURACAO | NUMBER(5,0) | Chave da configuração que o usuário persiste. | CHAVE PRIMÁRIA (PK) | — |
| CODPERFIL | NUMBER(22,0) | Compoem a chave da tabela e liga ao codigo do perfil para um configuração | OPERACIONAL | — |
| CONFIGURACAO | CLOB | Campo para big strings,  que contem dados que o usuário persistiu. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
