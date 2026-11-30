<!-- Source: PHP Documentation, php/doc-en, reference/tokenizer/phptoken/isIgnorable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PhpToken::isIgnorable

Tells whether the token would be ignored by the PHP parser.

# Description

    bool PhpToken::isIgnorable()

Tells whether the token would be ignored by the PHP parser.

# Parameters

# Return Values

A boolean value whether the token would be ignored by the PHP parser (such as whitespace or comments).

# Examples

<div class="example">

<div class="title">

`PhpToken::isIgnorable` example

</div>

```
<?php
$echo = new PhpToken(T_ECHO, 'echo');
var_dump($echo->isIgnorable());   // -> bool(false)

$space = new PhpToken(T_WHITESPACE, ' ');
var_dump($space->isIgnorable());  // -> bool(true)

   
```

</div>

# See Also

PhpToken::tokenize
