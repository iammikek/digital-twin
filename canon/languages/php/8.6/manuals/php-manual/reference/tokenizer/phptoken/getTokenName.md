<!-- Source: PHP Documentation, php/doc-en, reference/tokenizer/phptoken/getTokenName.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PhpToken::getTokenName

Returns the name of the token.

# Description

    string PhpToken::getTokenName()

Returns the name of the token.

# Parameters

# Return Values

An ASCII character for single-char tokens, or one of T\_\* constant names for known tokens (see [???](#tokens)), or `null` for unknown tokens.

# Examples

<div class="example">

<div class="title">

`PhpToken::getTokenName` example

</div>

```
<?php
// known token
$token = new PhpToken(T_ECHO, 'echo');
var_dump($token->getTokenName());   // -> string(6) "T_ECHO"

// single-char token
$token = new PhpToken(ord(';'), ';');
var_dump($token->getTokenName());   // -> string(1) ";"

// unknown token
$token = new PhpToken(10000 , "\0");
var_dump($token->getTokenName());   // -> NULL

   
```

</div>

# See Also

PhpToken::tokenize

token_name
