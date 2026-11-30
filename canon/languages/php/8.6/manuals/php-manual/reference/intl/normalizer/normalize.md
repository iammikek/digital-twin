<!-- Source: PHP Documentation, php/doc-en, reference/intl/normalizer/normalize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Normalizer::normalize

normalizer_normalize

Normalizes the input provided and returns the normalized string

# Description

    string Normalizer::normalize(string $string, [int $form = Normalizer::FORM_C])

    string normalizer_normalize(string $string, [int $form = Normalizer::FORM_C])

Normalizes the input provided and returns the normalized string

# Parameters

`string`  
The input string to normalize

`form`  
One of the normalization forms.

# Return Values

The normalized string or `false` if an error occurred.

# Examples

<div class="example">

<div class="title">

`normalizer_normalize` example

</div>

```
    
<?php
$char_A_ring = "\xC3\x85"; // 'LATIN CAPITAL LETTER A WITH RING ABOVE' (U+00C5)
$char_combining_ring_above = "\xCC\x8A";  // 'COMBINING RING ABOVE' (U+030A)
 
$char_1 = normalizer_normalize( $char_A_ring, Normalizer::FORM_C );
$char_2 = normalizer_normalize( 'A' . $char_combining_ring_above, Normalizer::FORM_C );
 
echo urlencode($char_1);
echo ' ';
echo urlencode($char_2);
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
    
<?php
$char_A_ring = "\xC3\x85"; // 'LATIN CAPITAL LETTER A WITH RING ABOVE' (U+00C5)
$char_combining_ring_above = "\xCC\x8A";  // 'COMBINING RING ABOVE' (U+030A)
 
$char_1 = Normalizer::normalize( $char_A_ring, Normalizer::FORM_C );
$char_2 = Normalizer::normalize( 'A' . $char_combining_ring_above, Normalizer::FORM_C );
 
echo urlencode($char_1);
echo ' ';
echo urlencode($char_2);
?>

   
```

</div>

       
    %C3%85 %C3%85

      

# See Also

`normalizer_is_normalized`
