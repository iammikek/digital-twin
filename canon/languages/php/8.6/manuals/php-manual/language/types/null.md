<!-- Source: PHP Documentation, php/doc-en, language/types/null.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# NULL

The `null` type is PHP's unit type, i.e. it has only one value: `null`.

Undefined and `unset` variables resolve to the value `null`.

## Syntax

There is only one value of type `null`, and that is the case-insensitive constant `null`.

<div class="informalexample">

```
<?php
$var = NULL;       
?>

   
```

</div>

## Casting to `null`

Casting a variable to `null` using `(unset) $var` will *not* remove the variable or unset its value. It will only return a `null` value.

## See Also

`is_null`, `unset`
