<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunction/isanonymous.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunction::isAnonymous

Checks if a function is anonymous

# Description

    bool ReflectionFunction::isAnonymous()

Checks if a function is [anonymous](#functions.anonymous).

# Parameters

# Return Values

Returns `true` if the function is anonymous, otherwise `false`.

# Examples

<div class="example">

<div class="title">

ReflectionFunction::isAnonymous example

</div>

```
<?php

$rf = new ReflectionFunction(function() {});
var_dump($rf->isAnonymous());

$rf = new ReflectionFunction('strlen');
var_dump($rf->isAnonymous());
?>

    
```

    bool(true)
    bool(false)

        

</div>

# See Also

[Anonymous functions](#functions.anonymous)
