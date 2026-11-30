<!-- Source: PHP Documentation, php/doc-en, reference/tokenizer/functions/token-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

token_name

Get the symbolic name of a given PHP token

# Description

    string token_name(int $id)

`token_name` gets the symbolic name for a PHP `id` value.

# Parameters

`id`  
The token value.

# Return Values

The symbolic name of the given `id`.

# Examples

<div class="example">

<div class="title">

`token_name` example

</div>

```
<?php
// 260 is the token value for the T_EVAL token
echo token_name(260);        // -> "T_EVAL"

// a token constant maps to its own name
echo token_name(T_FUNCTION); // -> "T_FUNCTION"
?>

    
```

</div>

# See Also

List of Parser Tokens

PhpToken::getTokenName
