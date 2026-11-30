<!-- Source: PHP Documentation, php/doc-en, language/predefined/generator/key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Generator::key

Get the yielded key

# Description

    mixed Generator::key()

Gets the key of the yielded value.

# Parameters

# Return Values

Returns the yielded key.

# Examples

<div class="example">

<div class="title">

Generator::key example

</div>

```
<?php

function Gen()
{
    yield 'key' => 'value';
}

$gen = Gen();

echo "{$gen->key()} => {$gen->current()}";

    
```

    key => value

        

</div>
