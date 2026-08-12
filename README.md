# Guia de Submissão de Projetos com Fomento via Fundação de Apoio

Site de documentação da Diretoria de Relações Institucionais (DREI) do Instituto Federal
do Tocantins. Reúne o passo a passo completo, do fomento confirmado à prestação de contas,
incluindo os procedimentos no SUAP e no SEI.

Construído com Jekyll e publicado pelo GitHub Pages. Não requer instalação de nada para ser
editado: todo o conteúdo é texto simples, alterável pelo navegador.

## Publicar

1. Crie um repositório no GitHub, por exemplo `guia-fundacao-apoio`.
2. Envie todo o conteúdo desta pasta para a branch `main`.
3. Em **Settings > Pages**, escolha *Deploy from a branch*, branch `main`, pasta `/ (root)`.
4. Ajuste `baseurl` e `url` no `_config.yml` conforme o nome do usuário e do repositório.

O site fica disponível em `https://USUARIO.github.io/NOME-DO-REPOSITORIO/`.

## O que editar

| Quero mudar | Arquivo |
|---|---|
| Título, contatos, endereços de sistema, versão | `_config.yml` |
| Itens do checklist e números de documento modelo no SEI | `_data/documentos.yml` |
| Etapas, responsáveis e prazos | `_data/etapas.yml` |
| Menu lateral | `_data/nav.yml` |
| Texto de uma página | arquivo `.md` correspondente em `documentacao/` |
| Cores e tipografia | `assets/css/estilo.css` |

A página **Como editar este guia**, dentro do próprio site, traz instruções detalhadas para
quem não tem familiaridade com GitHub.

## Estrutura

```
_config.yml                 configuração geral
_data/
  nav.yml                   menu lateral
  documentos.yml            checklist, em cinco blocos por responsável
  etapas.yml                as sete etapas do fluxo
_layouts/pagina.html        estrutura de todas as páginas
_includes/                  trechos reutilizáveis (checklist, trilha, paginação)
assets/css/estilo.css       aparência
assets/js/guia.js           menu, busca e progresso do checklist
index.md                    apresentação
documentacao/
  inicio/                   antes de começar
  etapas/                   passo a passo, etapas 1 a 7
  referencia/               consulta rápida, glossário, referências
```

## Pré-visualização offline

O arquivo `previa.html`, na raiz, é uma versão de página única com todo o conteúdo, útil
para leitura e impressão antes da publicação. Ele é gerado a partir dos mesmos arquivos de
dados e precisa ser regerado após alterações relevantes.

## Licença e responsabilidade

Material de uso interno do IFTO. Em caso de divergência entre este guia e a norma citada,
prevalece a norma. O guia não substitui a manifestação da Procuradoria Federal junto ao
IFTO.
