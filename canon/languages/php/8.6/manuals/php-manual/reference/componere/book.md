<!-- Source: PHP Documentation, php/doc-en, reference/componere/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

Componere <sub>(latin, English: compose)</sub> targets production environments and provides an API for composition of classes, monkey patching, and casting.

<div class="formalpara">

<div class="title">

Composition:

</div>

`Componere\Definition` is used to define (or redefine) a class at runtime; The class can then be registered, and in the case of redefinition it replaces the original class for as long as the `Componere\Definition` exists.

</div>

<div class="formalpara">

<div class="title">

Patching:

</div>

`Componere\Patch` is used to change the class of a specific instance of an object at runtime; Upon application the patch will remain applied for as long as the `Componere\Patch` exists, and can be reverted explicitly.

</div>

<div class="formalpara">

<div class="title">

Casting:

</div>

`Componere\` casting functions can cast among user defined compatible types; Where compatible means `Type` is sub or super to the type of `object`.

</div>
