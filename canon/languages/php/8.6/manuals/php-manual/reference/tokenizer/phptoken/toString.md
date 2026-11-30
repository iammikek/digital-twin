<!-- Source: PHP Documentation, php/doc-en, reference/tokenizer/phptoken/toString.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PhpToken::\_\_toString

Returns the textual content of the token.

# Description

    string PhpToken::__toString()

Returns the textual content of the token.

# Parameters

# Return Values

A textual content of the token.

# Examples

<div class="example">

<div class="title">

`PhpToken::__toString` example

</div>

```
<?php
$token = new PhpToken(T_ECHO, 'echo');
echo $token;

   
```

    echo

       

</div>

# See Also

token_name
