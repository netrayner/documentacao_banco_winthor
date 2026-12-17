# 📊 Tabela: PCDICIONARIOITEM

> **Descrição (Oracle):** Campos das tabelas que compõe o dicionários de dados

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOMEOBJETO | VARCHAR2(100) | Nome da tabela | CHAVE PRIMÁRIA (PK) | — |
| NOMECAMPO | VARCHAR2(100) | Nome do campo | CHAVE PRIMÁRIA (PK) | — |
| AJUDA | VARCHAR2(255) | Ajuda para o campo, montagem do hint das telas | OPERACIONAL | — |
| TITULO | VARCHAR2(150) | Legenda do campo, curta descrição do mesmo | OPERACIONAL | — |
| CODROTULO | VARCHAR2(40) | Nome do rótulo default, valor padrão para este campo. Campo Default | OPERACIONAL | — |
| MASCARA | VARCHAR2(30) | Máscara, utilizado para formatar campos. Campo Default | OPERACIONAL | — |
| NOMEEDITOR | VARCHAR2(30) | Editor do cxVerticalGrid usado neste campo no cadastro | OPERACIONAL | — |
| AUTOGERAR | VARCHAR2(150) | S => Campo auto-gerado sempre, N => Campo nao auto-gerado, Tabela.Campo="valor" => Se true, o campo e auto-gerado | OPERACIONAL | — |
| CRIADOPELOCLIENTE | CHAR(1) | Indica se o campo foi criado pelo cliente ou pela PC | OPERACIONAL | — |
| FORMULAAUTOGERACAO | VARCHAR2(200) | Indica a formula para auto-gerar o valor deste registro. Usado em conjunto com o campo AutoGerar. | OPERACIONAL | — |
| USUARIOCRIADOR | VARCHAR2(50) | Usuário que criou o campo no banco de dados | OPERACIONAL | — |
| CHARCASE | CHAR(1) | Formato das letras: U - Caixa alta/ Maiúsculo, N - Livre, L - Caixa baixa / minúsculo | OPERACIONAL | — |
| PSQRETIRACARACTERES | CHAR(1) | Retirar caracteres especiais de campos e filtro durante a pesquisa. Ex.: CGC, CPF, IE | OPERACIONAL | — |
| MULTIEDICAO | VARCHAR2(1) | Se o campo aceita ser processado na multi edição, através das teclas F11 e F10 do grid horizontal | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de criação do registro | OPERACIONAL | — |
| CRIPTOGRAFAR | VARCHAR2(1) | Criptografar informação no banco. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
