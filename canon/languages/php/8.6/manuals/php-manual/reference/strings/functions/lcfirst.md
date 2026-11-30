<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/lcfirst.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

lcfirst

Make a string's first character lowercase

# Description

    string lcfirst(string $string)

Returns a string with the first character of `string` lowercased if that character is an ASCII character in the range `"A"` (0x41) to `"Z"` (0x5a).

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

`lcfirst` example

</div>

```
<?php
$foo = 'HelloWorld';
echo lcfirst($foo), PHP_EOL;             // helloWorld

$bar = 'HELLO WORLD!';
echo lcfirst($bar), PHP_EOL;             // hELLO WORLD!
echo lcfirst(strtoupper($bar)), PHP_EOL; // hELLO WORLD!
?>

    
```

</div>

# See Also

`ucfirst`, `strtolower`, `strtoupper`, `ucwords`
