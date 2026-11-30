<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-com.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_com

Calculates one's complement

# Description

    GMP gmp_com(GMP $num)

Returns the one's complement of `num`.

# Parameters

`num`  

# Return Values

Returns the one's complement of `num`, as a GMP number.

# Examples

<div class="example">

<div class="title">

`gmp_com` example

</div>

```
<?php
$com = gmp_com("1234");
echo gmp_strval($com) . "\n";
?>

   
```

    -1235

       

</div>
