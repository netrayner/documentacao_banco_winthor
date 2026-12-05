# Changelog

Todas as mudanças relevantes deste repositório são registradas aqui, em ordem cronológica inversa.

## [Não lançado]

### Adicionado

- `LICENSE` (MIT) — o repositório não tinha nenhuma licença; sem ela, tecnicamente não era open source.
- `CONTRIBUTING.md` — como contribuir, com foco em corrigir descrições de colunas.
- `scripts/normalize_dictionary.py` — script para trocar o marcador `NaN` por `Sem descrição` (descrição) ou `—` (sem tabela relacionada) e normalizar quebras de linha (CRLF → LF) nos arquivos de tabela.
- Seção "Limitações conhecidas" no `README.md`, documentando os `NaN`, as tabelas em largura fixa e o arquivo duplicado `llms-full.txt` / `DICIONARIO_WINTHOR_COMPLETO.md`.
- Seção "Como usar como contexto em IAs" com exemplo para Grok / Grok Build.

### Corrigido

- Links quebrados no `README.md`: `PCPEDCOMP.md`, `PCITEMCOMP.md` e `PCNFENTI.md` não existiam. O módulo de Compras agora aponta para `PCPEDCOMPRAOPERLOGCAB.md` e `PCNFENT.md`, que existem.
- Exemplo de prompt do README citava `PCUSUR.md`, que não existe. Trocado por `PCSUPERV.md`.
- Números do README: `llms-full.txt` tem 149.476 linhas (não "mais de 74.000") e o repositório tem 2.505 tabelas e ~51.175 colunas.
- `ai.txt`: corrigido o mesmo número de linhas (149.476).

### Próximos passos (não feito nesta leva)

- Rodar `scripts/normalize_dictionary.py` em todos os arquivos de tabela e commitar o resultado (são 2.496 arquivos com `NaN`).
- Converter as tabelas de largura fixa para tabelas Markdown de verdade (`| Coluna | Tipo | Descrição | Restrição | FK |`), para renderizar bem no GitHub.
- Remover um dos dois arquivos duplicados (`llms-full.txt` ou `DICIONARIO_WINTHOR_COMPLETO.md`) e manter só um como fonte canônica.
- Registrar a versão do WinThor e a data da extração a cada regeneração do dicionário.

## 2026-10-07

- Última atualização do conteúdo do dicionário antes desta leva de melhorias (último push no GitHub).

## 2026-08-10

- Criação do repositório, com o dicionário gerado automaticamente a partir do banco Oracle do WinThor.
