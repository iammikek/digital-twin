<!-- Source: PHP Documentation, php/doc-en, language/control-structures/alternative-syntax.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Alternative syntax for control structures

PHP offers an alternative syntax for some of its control structures; namely, `if`, `while`, `for`, `foreach`, `switch`, and `declare`. In each case, the basic form of the alternate syntax is to change the opening brace to a colon (:) and the closing brace to `endif;`, `endwhile;`, `endfor;`, `endforeach;`, `endswitch;`, or `enddeclare;`, respectively.

<div class="informalexample">

```
<?php
$a = 5;
if ($a == 5): ?>
A is equal to 5
<?php endif; ?>

   
```

    A is equal to 5

       

</div>

In the above example, the HTML block "A is equal to 5" is nested within an `if` statement written in the alternative syntax. The HTML block would be displayed only if `$a` is equal to 5.

The alternative syntax applies to `else` and `elseif` as well. The following is an `if` structure with `elseif` and `else` in the alternative format:

<div class="informalexample">

```
<?php
$a = 5;
if ($a == 5):
    echo "a equals 5";
    echo "...";
elseif ($a == 6):
    echo "a equals 6";
    echo "!!!";
else:
    echo "a is neither 5 nor 6";
endif;

   
```

    a equals 5...

       

</div>

> [!NOTE]
> Mixing syntaxes in the same control block is not supported.

> [!WARNING]
> Any output (including whitespace) between a `switch` statement and the first `case` will result in a syntax error. For example, this is invalid:
>
> <div class="informalexample">
>
> ```
> <?php
> $foo = 1;
> switch ($foo): ?>
>     <?php case 1: ?>
>     Foo is 1
> <?php endswitch; ?>
>
>    
> ```
>
>     Parse error: syntax error, unexpected T_INLINE_HTML "    ", expecting "endswitch" or "case" or "default" in script on line 4
>
>        
>
> </div>
>
> Whereas this is valid, as the trailing newline after the `switch` statement is considered part of the closing `?>` and hence nothing is output between the `switch` and `case`:
>
> <div class="informalexample">
>
> ```
> <?php
> $foo = 1;
> switch ($foo): ?>
> <?php case 1: ?>
>     Foo is 1
> <?php endswitch; ?>
>
>    
> ```
>
>         Foo is 1
>
>        
>
> </div>

See also [while](#control-structures.while), [for](#control-structures.for), and [if](#control-structures.if) for further examples.
