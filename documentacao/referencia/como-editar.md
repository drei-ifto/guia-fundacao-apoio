---
title: Como editar este guia
secao: Referência
resumo: Todo o conteúdo está em arquivos de texto simples. Você corrige pelo navegador, sem instalar nada, e o site se reconstrói sozinho em poucos minutos.
---

## O princípio

Este guia não tem banco de dados nem painel administrativo. Ele é um conjunto de arquivos de
texto guardados no GitHub. Quando você salva uma alteração, o site é reconstruído
automaticamente e a mudança aparece em dois a três minutos.

Isso significa duas coisas boas. A primeira é que qualquer pessoa autorizada corrige o guia
em poucos minutos. A segunda é que todo o histórico fica registrado: quem mudou, o que
mudou e quando.

## Editar uma página de texto

<ol class="passos" markdown="1">

<li markdown="1"><strong>Abra o repositório no GitHub</strong>

Entre no repositório do guia com a sua conta. Você precisa ter permissão de escrita; se não
tiver, peça à DREI.
</li>

<li markdown="1"><strong>Localize o arquivo da página</strong>

As páginas ficam na pasta <code>documentacao/</code>, organizadas em três subpastas que
correspondem às seções do menu:

<ul>
<li><code>documentacao/inicio/</code> para "Antes de começar"</li>
<li><code>documentacao/etapas/</code> para o "Passo a passo"</li>
<li><code>documentacao/referencia/</code> para "Consulta rápida" e "Referência"</li>
</ul>

A página de apresentação é o arquivo <code>index.md</code>, na raiz.
</li>

<li markdown="1"><strong>Clique no ícone de lápis</strong>

Fica no canto superior direito do arquivo, com a legenda "Edit this file".
</li>

<li markdown="1"><strong>Altere o texto</strong>

O texto usa Markdown, uma notação simples. Veja a tabela mais abaixo. Não mexa no bloco
entre as linhas de três traços no topo do arquivo, exceto para mudar o título.
</li>

<li markdown="1"><strong>Salve</strong>

Clique em "Commit changes". Escreva uma frase curta dizendo o que mudou, por exemplo
"Atualiza prazo do CONSUP". Confirme.
</li>

<li markdown="1"><strong>Aguarde de dois a três minutos</strong>

Recarregue o site. A alteração estará no ar.
</li>

</ol>

## Cadastrar um documento modelo do SEI

Esta é a edição mais frequente e a mais útil. Sempre que um processo for concluído com
sucesso, registre os números dos documentos para que os próximos coordenadores partam de
algo pronto.

Abra o arquivo <code>_data/documentos.yml</code>, localize o item pelo nome e preencha o
campo <code>sei_modelo</code> entre as aspas.

```yaml
      - nome: Plano de Trabalho
        base: Res. CONSUP/IFTO nº 310/2024, art. 6º, V
        quem: Coordenador do projeto
        sei_modelo: "3273001"          # era ""
        obs: >-
          Precisa conter os nove elementos do inciso V.
```

Salve. O número passa a aparecer em verde no checklist e na tabela de modelos, no lugar de
"a definir".

Para registrar um processo inteiro como referência, edite a tabela da página
<code>documentacao/referencia/modelos-sei.md</code>, substituindo os campos "a definir".

## Acrescentar um documento ao checklist

No mesmo arquivo <code>_data/documentos.yml</code>, copie um item inteiro e cole logo abaixo,
mantendo exatamente os mesmos espaços à esquerda. Depois altere os campos.

```yaml
      - nome: Nome do documento como aparece no SEI
        base: Dispositivo que fundamenta a exigência
        quem: Quem elabora ou fornece
        sei_modelo: ""
        obs: >-
          Orientação prática, em uma ou duas frases.
        critico: true
```

<div class="aviso aviso-alerta">
<span class="rot">A indentação importa</span>
<p>Em arquivos <code>.yml</code>, os espaços à esquerda definem a estrutura. Use sempre
espaços, nunca tabulação, e mantenha o mesmo alinhamento dos itens vizinhos. Se o site parar
de atualizar depois de uma edição, quase sempre é isso.</p>
</div>

O campo <code>critico: true</code> destaca o item em vermelho e adiciona o selo "reprova o
processo". Reserve-o para o que efetivamente derruba o processo na análise jurídica. Se o
item não for crítico, apague essa linha inteira.

## Acrescentar uma página nova

<ol class="passos" markdown="1">

<li markdown="1"><strong>Crie o arquivo</strong>

Na pasta adequada, use o botão "Add file" e depois "Create new file". Dê um nome com letras
minúsculas e hifens, terminando em <code>.md</code>. Por exemplo:
<code>documentacao/referencia/modelo-de-oficio.md</code>.
</li>

<li markdown="1"><strong>Comece pelo cabeçalho</strong>

As quatro primeiras linhas precisam ser exatamente neste formato:

```
---
title: Modelo de ofício à fundação
secao: Consulta rápida
resumo: Texto curto que aparece em destaque abaixo do título.
---
```
</li>

<li markdown="1"><strong>Escreva o conteúdo abaixo do cabeçalho</strong>
</li>

<li markdown="1"><strong>Inclua a página no menu</strong>

Sem isso, a página existe mas ninguém a encontra. Abra <code>_data/nav.yml</code> e
acrescente o item na seção desejada:

```yaml
    - titulo: Modelo de ofício à fundação
      url: /documentacao/referencia/modelo-de-oficio/
```

A <code>url</code> é o caminho do arquivo sem a extensão <code>.md</code>, com barra no fim.
</li>

</ol>

## Notação de texto

<div class="tabela-rolavel" markdown="1">

| Para obter | Escreva |
|---|---|
| Título de seção | `## Título` |
| Subtítulo | `### Subtítulo` |
| **Negrito** | `**texto**` |
| _Itálico_ | `_texto_` |
| Lista simples | `- item` no início da linha |
| Lista numerada | `1. item` no início da linha |
| Link | `[texto visível](https://endereco)` |
| Link para outra página do guia | `[texto]({% raw %}{{ '/documentacao/etapas/2-suap/' | relative_url }}{% endraw %})` |
| Tabela | linhas separadas por `\|`, com uma linha de `\|---\|---\|` abaixo do cabeçalho |

</div>

## Caixas de aviso

Copie o bloco correspondente e troque o texto.

```html
<div class="aviso aviso-info">
<span class="rot">Título do aviso</span>
<p>Informação complementar, em tom neutro.</p>
</div>
```

Troque a segunda classe conforme o tom desejado:

- `aviso-info`, azul, para informação complementar.
- `aviso-ok`, verde, para boa prática ou atalho legítimo.
- `aviso-alerta`, amarelo, para cuidado que evita retrabalho.
- `aviso-erro`, vermelho, para o que derruba o processo.

## Mudar títulos, contatos e endereços

Estão todos no arquivo <code>_config.yml</code>, na raiz. Ali você altera o título do guia, o
nome do setor, o endereço de e-mail, a versão e os endereços do SUAP e do SEI. Depois de
alterar o <code>_config.yml</code>, a reconstrução leva um pouco mais de tempo.

## Publicar o site pela primeira vez

<ol class="passos" markdown="1">

<li markdown="1"><strong>Crie o repositório</strong>

No GitHub, crie um repositório novo. Sugestão de nome: <code>guia-fundacao-apoio</code>.
</li>

<li markdown="1"><strong>Envie os arquivos</strong>

Use "Add file" e depois "Upload files", arrastando todo o conteúdo da pasta do guia.
</li>

<li markdown="1"><strong>Ative o GitHub Pages</strong>

Vá em "Settings", depois "Pages". Em "Source", escolha "Deploy from a branch", selecione a
branch <code>main</code> e a pasta <code>/ (root)</code>. Salve.
</li>

<li markdown="1"><strong>Ajuste o endereço no <code>_config.yml</code></strong>

Se o usuário do GitHub for <code>drei-ifto</code> e o repositório se chamar
<code>guia-fundacao-apoio</code>, o site sairá em
<code>https://drei-ifto.github.io/guia-fundacao-apoio/</code>. Então:

```yaml
baseurl: "/guia-fundacao-apoio"
url: "https://drei-ifto.github.io"
```

Se o nome do repositório for diferente, o <code>baseurl</code> muda junto. Errar esse campo
é o motivo mais comum de o site aparecer sem formatação.
</li>

<li markdown="1"><strong>Aguarde a primeira publicação</strong>

A primeira construção leva alguns minutos. O endereço aparece na própria página "Pages".
</li>

</ol>

<div class="aviso aviso-info">
<span class="rot">Se algo der errado</span>
<p>Na aba "Actions" do repositório aparece o registro de cada tentativa de construção. Uma
marca vermelha indica erro, e clicando nela você vê a linha e o arquivo que causaram o
problema. Na quase totalidade dos casos é indentação em arquivo <code>.yml</code> ou um
cabeçalho de página sem as linhas de três traços.</p>
</div>

## Boas práticas de manutenção

- **Registre o motivo da mudança** na mensagem de commit. Daqui a um ano, será a única pista do porquê.
- **Atualize a versão** no <code>_config.yml</code> quando houver mudança relevante de conteúdo.
- **Não apague informação desatualizada sem substituir.** Se uma norma mudou, escreva a nova regra e registre a anterior entre parênteses. O histórico ajuda quem administra processos antigos.
- **Prefira corrigir a acrescentar.** Guia que cresce sem parar deixa de ser consultado.
