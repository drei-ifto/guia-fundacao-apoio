---
title: 2. Cadastro no SUAP
secao: Passo a passo
resumo: O projeto precisa existir no sistema acadêmico antes de virar processo administrativo. Este é o registro que sustenta equipe, metas e planos financeiros.
---

{% include etapas.html atual=2 %}

{% include ficha.html n=2 %}

## O que é o SUAP nesta história

O Sistema Unificado de Administração Pública é onde o projeto existe como objeto
acadêmico: equipe, metas, atividades, público atendido e planejamento financeiro. O SEI,
tratado na etapa seguinte, é onde o projeto existe como processo administrativo formal.
São registros complementares e obrigatórios.

Endereço de acesso: [{{ site.sistemas.suap }}]({{ site.sistemas.suap }}), com o usuário e a
senha institucionais.

<div class="aviso aviso-info">
<span class="rot">Módulo correto</span>
<p>Projetos de extensão são cadastrados no módulo Extensão e projetos de pesquisa no módulo
Pesquisa. O caminho de menu é <code>Extensão &gt; Projetos &gt; Submeter Projetos</code> ou
<code>Pesquisa &gt; Projetos &gt; Submeter projetos</code>, conforme a natureza. Havendo dúvida
sobre a classificação do projeto, resolva isso antes de cadastrar, porque migrar depois
não é possível.</p>
</div>

## Antes de abrir o sistema

Tenha em mãos, já resolvidos, os seguintes pontos. Preencher o SUAP com informação
provisória gera divergência com o plano de trabalho do SEI, e essa divergência aparece
na conferência final.

- Título, objetivo geral e objetivos específicos do projeto.
- Lista da equipe, com carga horária semanal de cada membro e vínculo como bolsista ou voluntário.
- Metas e atividades, com responsável e prazo de cada uma.
- Valores por elemento de despesa, coerentes com o que será pactuado com a fundação.
- Meses em que cada pagamento ocorrerá.

## Passo a passo do cadastro

<ol class="passos" markdown="1">
<li markdown="1"><strong>Localize o edital ou o fluxo de cadastro</strong>

Acesse a opção de submissão de projeto no menu lateral ou na página inicial após o login.
Selecione o edital ou a chamada correspondente e use a opção de adicionar projeto.
</li>

<li markdown="1"><strong>Preencha os dados do projeto</strong>

Atenção aos campos de preenchimento obrigatório. Enquanto o projeto não for enviado, o
proponente pode continuar editando. O servidor que submete o projeto passa
automaticamente a figurar como coordenador.
</li>

<li markdown="1"><strong>Registre a caracterização dos beneficiários</strong>

Informe o público-alvo previsto a ser atendido pelo projeto. É possível inserir mais de
um público. Este dado alimenta indicadores institucionais e é cobrado depois, na
prestação de contas.
</li>

<li markdown="1"><strong>Monte a equipe</strong>

Na aba de equipe, adicione os demais membros. O sistema pede a carga horária semanal de
cada um e o vínculo como bolsista ou voluntário.

<div class="aviso aviso-erro">
<span class="rot">Confira a proporção aqui</span>
<p>É neste momento que a regra dos dois terços de pessoas vinculadas ao IFTO precisa ser
verificada, e não depois. Corrigir a composição da equipe implica refazer metas, plano de
aplicação e plano de desembolso.</p>
</div>
</li>

<li markdown="1"><strong>Cadastre metas e atividades</strong>

Estabeleça o cronograma do projeto: as metas e atividades que atendem aos objetivos,
atribuindo responsáveis e membros da equipe executora a cada uma, com os respectivos
prazos.
</li>

<li markdown="1"><strong>Preencha o plano de aplicação</strong>

É o resumo do valor a ser desembolsado, distribuído pelos elementos de despesa previstos.
Os valores da memória de cálculo precisam ser idênticos aos do plano de aplicação.
</li>

<li markdown="1"><strong>Preencha o plano de desembolso</strong>

Detalha os meses em que os pagamentos ocorrerão. Os dados financeiros do plano de
aplicação e do plano de desembolso precisam estar estritamente relacionados.
</li>

<li markdown="1"><strong>Anexe os documentos</strong>

Insira os anexos exigidos pelo edital ou pelo fluxo de cadastro.
</li>

<li markdown="1"><strong>Envie o projeto</strong>

Confira tudo antes. Uma vez enviado, o projeto não retorna automaticamente ao proponente
para edição.
</li>
</ol>

## Coerência entre SUAP e SEI

Esta é a verificação que evita o retrabalho mais frequente deste processo. Os quatro
pares abaixo precisam bater exatamente.

<div class="tabela-rolavel" markdown="1">

| No SUAP | No SEI | Precisa coincidir em |
|---|---|---|
| Plano de aplicação | Plano de trabalho, discriminação dos recursos | Valor total e valor por rubrica |
| Plano de desembolso | Plano de trabalho, cronograma | Meses e valores de cada parcela |
| Aba de equipe | Plano de trabalho, equipe executora | Nomes, função, vínculo e carga horária |
| Metas e atividades | Plano de trabalho, metas e cronograma | Descrição, responsável e prazo |

</div>

<div class="aviso aviso-alerta">
<span class="rot">Sobre assinaturas de pessoas de fora do IFTO</span>
<p>Se algum documento precisar de assinatura de pessoa externa, incluindo representante da
fundação de apoio ou do financiador, o cadastro como usuário externo do SEI precisa ser
providenciado com antecedência. O interessado acessa
<a href="{{ site.sistemas.sei_externo }}">{{ site.sistemas.sei_externo }}</a>, baixa o Termo de
Declaração de Concordância e Veracidade e envia a documentação para
<a href="mailto:{{ site.sistemas.email_sei }}">{{ site.sistemas.email_sei }}</a>. A liberação não é
imediata, e esse é um atraso silencioso e evitável.</p>
</div>
