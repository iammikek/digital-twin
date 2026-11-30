<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/dom-adjacentposition.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The AdjacentPosition enum is used to specify where, relative to the context element, insertion should be performed using Dom\Element::insertAdjacentElement, Dom\Element::insertAdjacentText or Dom\Element::insertAdjacentHTML.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

AdjacentPosition

</div>

<div data-wrapper="1" role="enum">

BeforeBegin

</div>

<div data-wrapper="1" role="enum">

Insert before the context element. This is only possible if the element is in a document and has a parent.

</div>

<div data-wrapper="1" role="enum">

AfterBegin

</div>

<div data-wrapper="1" role="enum">

Insert before the first child of the context element.

</div>

<div data-wrapper="1" role="enum">

BeforeEnd

</div>

<div data-wrapper="1" role="enum">

Insert after the last child of the context element.

</div>

<div data-wrapper="1" role="enum">

AfterEnd

</div>

<div data-wrapper="1" role="enum">

Insert after the context element. This is only possible if the element is in a document and has a parent.

</div>
