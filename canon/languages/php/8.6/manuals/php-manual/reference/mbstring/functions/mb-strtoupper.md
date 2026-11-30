<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-strtoupper.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_strtoupper

Make a string uppercase

# Description

    string mb_strtoupper(string $string, [string $encoding = null])

Returns `string` with all alphabetic characters converted to uppercase.

# Parameters

`string`  
The `string` being uppercased.

`encoding`  

# Return Values

`string` with all alphabetic characters converted to uppercase.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`mb_strtoupper` example

</div>

```
<?php
$str = "Mary Had A Little Lamb and She LOVED It So";
$str = mb_strtoupper($str);
echo $str; // Prints MARY HAD A LITTLE LAMB AND SHE LOVED IT SO
?>

    
```

</div>

<div class="example">

<div class="title">

`mb_strtoupper` example with non-Latin UTF-8 text

</div>

```
<?php
$str = "Τάχιστη αλώπηξ βαφής ψημένη γη, δρασκελίζει υπέρ νωθρού κυνός";
$str = mb_strtoupper($str, 'UTF-8');
echo $str; // Prints ΤΆΧΙΣΤΗ ΑΛΏΠΗΞ ΒΑΦΉΣ ΨΗΜΈΝΗ ΓΗ, ΔΡΑΣΚΕΛΊΖΕΙ ΥΠΈΡ ΝΩΘΡΟΎ ΚΥΝΌΣ
?>

    
```

</div>

# Notes

By contrast to `strtoupper`, 'alphabetic' is determined by the Unicode character properties. Thus the behaviour of this function is not affected by locale settings and it can convert any characters that have 'alphabetic' property, such as a-umlaut (ä).

For more information about the Unicode properties, please see <https://www.unicode.org/reports/tr21/>.

# See Also

`mb_strtolower`, `mb_convert_case`, `strtoupper`
