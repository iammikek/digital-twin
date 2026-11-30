<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/ucfirst.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ucfirst

Make a string's first character uppercase

# Description

    string ucfirst(string $string)

Returns a string with the first character of `string` capitalized, if that character is an ASCII character in the range from `"a"` (0x61) to `"z"` (0x7a).

# Parameters

`string`  
The input string.

# Return Values

Returns the resulting string.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ucfirst` example

</div>

```
<?php
$foo = 'hello world!';
echo ucfirst($foo), PHP_EOL;             // Hello world!

$bar = 'HELLO WORLD!';
echo ucfirst($bar), PHP_EOL;             // HELLO WORLD!
echo ucfirst(strtolower($bar)), PHP_EOL; // Hello world!
?>

    
```

</div>

# See Also

`lcfirst`, `strtolower`, `strtoupper`, `ucwords`, `mb_convert_case`
