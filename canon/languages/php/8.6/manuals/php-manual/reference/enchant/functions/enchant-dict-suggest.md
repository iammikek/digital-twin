<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-dict-suggest.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_dict_suggest

Suggest spellings for a word

# Description

    array enchant_dict_suggest(EnchantDictionary $dictionary, string $word)

# Parameters

`word`  
Word to use for the suggestions.

# Return Values

Will returns an array of suggestions if the word is bad spelled.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

A `enchant_dict_suggest` example

</div>

```
<?php
$tag = 'en_US';
$r = enchant_broker_init();
if (enchant_broker_dict_exists($r,$tag)) {
    $d = enchant_broker_request_dict($r, $tag);

    $wordcorrect = enchant_dict_check($d, "soong");
    if (!$wordcorrect) {
        $suggs = enchant_dict_suggest($d, "soong");
        echo "Suggestions for 'soong':";
        print_r($suggs);
    }
}
?>

   
```

</div>

# See Also

enchant_dict_check

enchant_dict_quick_check
