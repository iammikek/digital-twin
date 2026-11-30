<!-- Source: PHP Documentation, php/doc-en, reference/tokenizer/phptoken/is.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PhpToken::is

Tells whether the token is of given kind.

# Description

    bool PhpToken::is(int $kind)

Tells whether the token is of given `kind`.

# Parameters

`kind`  
Either a single value to match the token's id or textual content, or an array thereof.

# Return Values

A boolean value whether the token is of given kind.

# Examples

<div class="example">

<div class="title">

`PhpToken::is` example

</div>

```
<?php
$token = new PhpToken(T_ECHO, 'echo');
var_dump($token->is(T_ECHO));        // -> bool(true)
var_dump($token->is('echo'));        // -> bool(true)
var_dump($token->is(T_FOREACH));     // -> bool(false)
var_dump($token->is('foreach'));     // -> bool(false)

   
```

</div>

<div class="example">

<div class="title">

Usage with array

</div>

```
<?php
function isClassType(PhpToken $token): bool {
    return $token->is([T_CLASS, T_INTERFACE, T_TRAIT]);
}

$interface = new PhpToken(T_INTERFACE, 'interface');
var_dump(isClassType($interface));   // -> bool(true)

$function = new PhpToken(T_FUNCTION, 'function');
var_dump(isClassType($function));    // -> bool(false)

   
```

</div>

# See Also

token_name
