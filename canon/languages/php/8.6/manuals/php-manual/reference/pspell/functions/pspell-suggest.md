<!-- Source: PHP Documentation, php/doc-en, reference/pspell/functions/pspell-suggest.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pspell_suggest

Suggest spellings of a word

# Description

    array pspell_suggest(PSpell\Dictionary $dictionary, string $word)

`pspell_suggest` returns an array of possible spellings for the given word.

# Parameters

`dictionary`  

`word`  
The tested word.

# Return Values

Returns an array of possible spellings.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pspell_suggest` example

</div>

```
<?php
$pspell = pspell_new("en");

if (!pspell_check($pspell, "testt")) {
    $suggestions = pspell_suggest($pspell, "testt");

    foreach ($suggestions as $suggestion) {
        echo "Possible spelling: $suggestion<br />";
    }
}
?>

    
```

</div>
