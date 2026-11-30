<!-- Source: PHP Documentation, php/doc-en, reference/pspell/functions/pspell-check.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pspell_check

Check a word

# Description

    bool pspell_check(PSpell\Dictionary $dictionary, string $word)

`pspell_check` checks the spelling of a word.

# Parameters

`dictionary`  

`word`  
The tested word.

# Return Values

Returns `true` if the spelling is correct, `false` if not.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pspell_check` Example

</div>

```
<?php
$pspell = pspell_new("en");

if (pspell_check($pspell, "testt")) {
    echo "This is a valid spelling";
} else {
    echo "Sorry, wrong spelling";
}
?>

    
```

</div>
