<!-- Source: PHP Documentation, php/doc-en, reference/tokenizer/phptoken/tokenize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PhpToken::tokenize

Splits given source into PHP tokens, represented by PhpToken objects.

# Description

    array PhpToken::tokenize(string $code, [int $flags = 0])

Returns an array of PhpToken objects representing given `code`.

# Parameters

`code`  
The PHP source to parse.

`flags`  
Valid flags:

- `TOKEN_PARSE` - Recognises the ability to use reserved words in specific contexts.

# Return Values

An array of PHP tokens represented by instances of PhpToken or its descendants. This method returns `static[]` so that PhpToken can be seamlessly extended.

# Examples

<div class="example">

<div class="title">

`PhpToken::tokenize` example

</div>

```
<?php
$tokens = PhpToken::tokenize('<?php echo; ?>');

foreach ($tokens as $token) {
    echo "Line {$token->line}: {$token->getTokenName()} ('{$token->text}')", PHP_EOL;
}

   
```

    Line 1: T_OPEN_TAG ('<?php ')
    Line 1: T_ECHO ('echo')
    Line 1: ; (';')
    Line 1: T_WHITESPACE (' ')
    Line 1: T_CLOSE_TAG ('?>')

       

</div>

<div class="example">

<div class="title">

Extending PhpToken

</div>

```
<?php

class MyPhpToken extends PhpToken {
    public function getUpperText() {
        return strtoupper($this->text);
    }
}

$tokens = MyPhpToken::tokenize('<?php echo; ?>');
echo "'{$tokens[0]->getUpperText()}'";

   
```

    '<?PHP '

       

</div>

# See Also

token_get_all
