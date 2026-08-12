---
title: Documentos modelo no SEI
secao: Consulta rápida
resumo: Sempre que existir um documento modelo já aprovado, o número SEI aparece aqui, para você copiar em vez de redigir do zero.
---

## Como usar esta tabela

Localize o documento que precisa produzir, copie o número SEI indicado, abra esse documento
no sistema e use a função de duplicar ou copiar conteúdo. Partir de um modelo já aprovado
pela Procuradoria reduz drasticamente a chance de devolução.

<div class="aviso aviso-info">
<span class="rot">Enquanto os números não estiverem preenchidos</span>
<p>Os campos exibidos como <i>a definir</i> ainda não têm modelo indicado. Assim que um
processo bem-sucedido for concluído, os números devem ser cadastrados aqui, para que os
próximos coordenadores partam de algo pronto. Ver a página
<a href="{{ '/documentacao/referencia/como-editar/' | relative_url }}">Como editar este guia</a>,
seção "Cadastrar um documento modelo".</p>
</div>

## Tabela de modelos

<div class="tabela-rolavel" markdown="1">

| Bloco | Documento | Modelo SEI | Base normativa |
|---|---|---|---|
{% for b in site.data.documentos.blocos %}{% for it in b.itens %}| {{ b.id }} | {{ it.nome }} | {% if it.sei_modelo and it.sei_modelo != "" %}**{{ it.sei_modelo }}**{% else %}_a definir_{% endif %} | {{ it.base }} |
{% endfor %}{% endfor %}

</div>

## Processo de referência

Quando existir um processo concluído que sirva de modelo integral, registre-o abaixo
editando esta página. Um processo de referência é mais útil do que documentos avulsos,
porque mostra também a ordem de juntada e o encadeamento dos despachos.

<div class="tabela-rolavel" markdown="1">

| Item | Valor |
|---|---|
| Processo SEI de referência | _a definir_ |
| Campus | _a definir_ |
| Objeto | _a definir_ |
| Fundação de apoio | _a definir_ |
| Situação | _a definir_ |
| Observação | _a definir_ |

</div>

## Onde encontrar minutas institucionais

A Diretoria de Relações Institucionais mantém minutas e pareceres publicados no portal do
IFTO. Consulte antes de redigir qualquer instrumento:
[{{ site.sistemas.portal_drei }}]({{ site.sistemas.portal_drei }}).
