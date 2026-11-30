<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-convert-variables.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_convert_variables

Convert character code in variable(s)

# Description

    string mb_convert_variables(string $to_encoding, array $from_encoding, mixed $var, mixed $vars)

Converts character encoding of variables `var` and `vars` in encoding `from_encoding` to encoding `to_encoding`.

`mb_convert_variables` join strings in Array or Object to detect encoding, since encoding detection tends to fail for short strings. Therefore, it is impossible to mix encoding in single array or object.

# Parameters

`to_encoding`  
The encoding that the `string` is being converted to.

`from_encoding`  
The current encoding of the variables. Multiple encodings may be specified as an `array` or comma separated `string`, in which case the encoding is detected among the listed encodings. `"auto"` is expanded according to the [mbstring.language](#ini.mbstring.language) INI setting.

`var`  
`var` is the reference to the variable being converted. String, Array and Object are accepted. `mb_convert_variables` assumes all parameters have the same encoding.

`vars`  
Additional `var`s.

# Return Values

The character encoding before conversion for success, or `false` for failure.

# Examples

<div class="example">

<div class="title">

`mb_convert_variables` example

</div>

```
<?php
/* Convert variables $post1, $post2 to internal encoding */
$interenc = mb_internal_encoding();
$inputenc = mb_convert_variables($interenc, "ASCII,UTF-8,SJIS-win", $post1, $post2);
?>

    
```

</div>
