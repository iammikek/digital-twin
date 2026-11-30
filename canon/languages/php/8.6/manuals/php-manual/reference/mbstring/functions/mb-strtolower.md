<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-strtolower.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_strtolower

Make a string lowercase

# Description

    string mb_strtolower(string $string, [string $encoding = null])

Returns `string` with all alphabetic characters converted to lowercase.

# Parameters

`string`  
The `string` being lowercased.

`encoding`  

# Return Values

`string` with all alphabetic characters converted to lowercase.

# Errors/Exceptions

# Changelog

| Version | Description                                                      |
|---------|------------------------------------------------------------------|
| 8.3.0   | Implemented conditional casing rules for the Greek letter sigma. |

# Examples

<div class="example">

<div class="title">

`mb_strtolower` example

</div>

```
<?php
$str = "Mary Had A Little Lamb and She LOVED It So";
$str = mb_strtolower($str);
echo $str; // Prints mary had a little lamb and she loved it so
?>

    
```

</div>

<div class="example">

<div class="title">

`mb_strtolower` example with non-Latin UTF-8 text

</div>

```
<?php
$str = "Τάχιστη αλώπηξ βαφής ψημένη γη, δρασκελίζει υπέρ νωθρού κυνός";
$str = mb_strtolower($str, 'UTF-8');
echo $str; // Prints τάχιστη αλώπηξ βαφής ψημένη γη, δρασκελίζει υπέρ νωθρού κυνός
?>

    
```

</div>

# Notes

By contrast to `strtolower`, 'alphabetic' is determined by the Unicode character properties. Thus the behaviour of this function is not affected by locale settings and it can convert any characters that have 'alphabetic' property, such as a-umlaut (ä).

For more information about the Unicode properties, please see <https://www.unicode.org/reports/tr21/>.

# See Also

`mb_strtoupper`, `mb_convert_case`, `strtolower`
