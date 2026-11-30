<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-dict-quick-check.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_dict_quick_check

Check the word is correctly spelled and provide suggestions

# Description

    bool enchant_dict_quick_check(EnchantDictionary $dictionary, string $word, [array $suggestions = null])

If the word is correctly spelled return `true`, otherwise return `false`, if suggestions variable is provided, fill it with spelling alternatives.

# Parameters

`word`  
The word to check

`suggestions`  
If the word is not correctly spelled, this variable will contain an array of suggestions.

# Return Values

Returns `true` if the word is correctly spelled or `false`

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

A `enchant_dict_quick_check` example

</div>

```
<?php
$tag = 'en_US';
$r = enchant_broker_init();

if (enchant_broker_dict_exists($r,$tag)) {
    $d = enchant_broker_request_dict($r, $tag);
    enchant_dict_quick_check($d, 'soong', $suggs);
    print_r($suggs);
}
?>

   
```

    Array
    (
        [0] => song
        [1] => snog
        [2] => soon
        [3] => Sang
        [4] => Sung
        [5] => sang
        [6] => sung
        [7] => sponge
        [8] => spongy
        [9] => snag
        [10] => snug
        [11] => sonic
        [12] => sing
        [13] => songs
        [14] => Son
        [15] => Sonja
        [16] => Synge
        [17] => son
        [18] => Sejong
        [19] => sarong
        [20] => sooner
        [21] => Sony
        [22] => sown
        [23] => scone
        [24] => song's
    )

       

</div>

# See Also

enchant_dict_check

enchant_dict_suggest
