<!-- Source: PHP Documentation, php/doc-en, reference/intl/transliterator/listids.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Transliterator::listIDs

transliterator_list_ids

Get transliterator IDs

# Description

    array Transliterator::listIDs()

    array transliterator_list_ids()

Returns an array with the registered transliterator IDs.

# Parameters

# Return Values

An `array` of registered transliterator IDs on success, .

# Examples

<div id="transliterator.listids.example.basic" class="example">

<div class="title">

Retrieving the registered transliterator IDs

</div>

```
<?php
print_r(Transliterator::listIDs());
?>

   
```

    Array
    (
        [0] => ASCII-Latin
        [1] => Accents-Any
        [2] => Amharic-Latin/BGN
        [3] => Any-Accents
        [4] => Any-Publishing
    ...
        [650] => Any-ps_Latn/BGN
        [651] => Any-tk/BGN
        [652] => Any-ch_FONIPA
        [653] => Any-cs_FONIPA
        [654] => Any-cy_FONIPA
    )

       

</div>

# See Also

Transliterator::getErrorMessage, Transliterator::transliterate
