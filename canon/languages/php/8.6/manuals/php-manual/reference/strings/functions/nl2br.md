<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/nl2br.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

nl2br

Inserts HTML line breaks before all newlines in a string

# Description

    string nl2br(string $string, [bool $use_xhtml = true])

Returns `string` with `<br />` or `<br>` inserted before all newlines (`\r\n`, `\n\r`, `\n` and `\r`).

# Parameters

`string`  
The input string.

`use_xhtml`  
Whether to use XHTML compatible line breaks or not.

# Return Values

Returns the altered string.

# Examples

<div class="example">

<div class="title">

Using `nl2br`

</div>

```
<?php
echo nl2br("foo isn't\n bar");
?>

    
```

    foo isn't<br />
     bar

        

</div>

<div class="example">

<div class="title">

Generating valid HTML markup using the `use_xhtml` parameter

</div>

```
<?php
echo nl2br("Welcome\r\nThis is my HTML document", false);
?>

    
```

    Welcome<br>
    This is my HTML document

        

</div>

<div class="example">

<div class="title">

Various newline separators

</div>

```
<?php
$string = "This\r\nis\n\ra\nstring\r";
echo nl2br($string);
?>

    
```

    This<br />
    is<br />
    a<br />
    string<br />

        

</div>

# See Also

`htmlspecialchars`, `htmlentities`, `wordwrap`, `str_replace`
