<!-- Source: PHP Documentation, php/doc-en, language/types/iterable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Iterables

`Iterable` is a built-in compile-time type alias for `array|Traversable`. From its introduction in PHP 7.1.0 and prior to PHP 8.2.0, `iterable` was a built-in pseudo-type that acted as the aforementioned type alias and could be used as a type declaration. An iterable type can be used in [`foreach`](#control-structures.foreach) and with `yield from` within a [generator](#language.generators).

> [!NOTE]
> Functions declaring iterable as a return type may also be [generators](#language.generators).
>
> <div class="example">
>
> <div class="title">
>
> Iterable generator return type example
>
> </div>
>
> ```
>      
> <?php
>
> function gen(): iterable {
>     yield 1;
>     yield 2;
>     yield 3;
> }
>
> foreach(gen() as $value) {
>     echo $value, "\n";
> }
> ?>
>
>     
> ```
>
> </div>
