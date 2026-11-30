<!-- Source: PHP Documentation, php/doc-en, reference/intl/normalizer/is-normalized.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Normalizer::isNormalized

normalizer_is_normalized

Checks if the provided string is already in the specified normalization form

# Description

    bool Normalizer::isNormalized(string $string, [int $form = Normalizer::FORM_C])

    bool normalizer_is_normalized(string $string, [int $form = Normalizer::FORM_C])

Checks if the provided string is already in the specified normalization form.

# Parameters

`string`  
The input string to normalize

`form`  
One of the normalization forms.

# Return Values

`true` if normalized, `false` otherwise or if there an error

# Examples

<div class="example">

<div class="title">

`normalizer_is_normalized` example

</div>

```
    
<?php
$char_A_ring = "\xC3\x85"; // 'LATIN CAPITAL LETTER A WITH RING ABOVE' (U+00C5)
$char_combining_ring_above = "\xCC\x8A";  // 'COMBINING RING ABOVE' (U+030A)
 
$char_orig = 'A' . $char_combining_ring_above;
$char_norm = normalizer_normalize( 'A' . $char_combining_ring_above, Normalizer::FORM_C );
 
echo ( normalizer_is_normalized($char_orig, Normalizer::FORM_C) ) ? "normalized" : "not normalized";
echo '; ';
echo ( normalizer_is_normalized($char_norm, Normalizer::FORM_C) ) ? "normalized" : "not normalized";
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
 
$char_orig = 'A' . $char_combining_ring_above;
$char_norm = Normalizer::normalize( 'A' . $char_combining_ring_above, Normalizer::FORM_C );
 
echo ( Normalizer::isNormalized($char_orig, Normalizer::FORM_C) ) ? "normalized" : "not normalized";
echo '; ';
echo ( Normalizer::isNormalized($char_norm, Normalizer::FORM_C) ) ? "normalized" : "not normalized";
?>

   
```

</div>

       
    not normalized; normalized

      

# See Also

`normalizer_normalize`
