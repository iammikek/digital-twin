<!-- Source: PHP Documentation, php/doc-en, language/operators/string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# String Operators

There are two `string` operators. The first is the concatenation operator ('.'), which returns the concatenation of its right and left arguments. The second is the concatenating assignment operator ('`.=`'), which appends the argument on the right side to the argument on the left side. Please read [Assignment Operators](#language.operators.assignment) for more information.

<div class="example">

<div class="title">

String Concatenating

</div>

```
<?php
$a = "Hello ";
$b = $a . "World!"; // now $b contains "Hello World!"
var_dump($b);

$a = "Hello ";
$a .= "World!";     // now $a contains "Hello World!"
var_dump($a);
?>

   
```

</div>

## See Also

[String type](#language.types.string), [String functions](#ref.strings)
