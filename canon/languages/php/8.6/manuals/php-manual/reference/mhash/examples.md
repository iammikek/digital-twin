<!-- Source: PHP Documentation, php/doc-en, reference/mhash/examples.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Examples

<div class="example">

<div class="title">

Computes the MD5 digest and hmac and print it out as hex

</div>

```
<?php
$input = "what do ya want for nothing?";
$hash = mhash(MHASH_MD5, $input);
echo "The hash is " . bin2hex($hash) . "<br />\n";
$hash = mhash(MHASH_MD5, $input, "Jefe");
echo "The hmac is " . bin2hex($hash) . "<br />\n";
?>

   
```

    The hash is d03cb659cbf9192dcd066272249f8412 
    The hmac is 750c783e6ab0b503eaa86e310a5db738 

       

</div>
