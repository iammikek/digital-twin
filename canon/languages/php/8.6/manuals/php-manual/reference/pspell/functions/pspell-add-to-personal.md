<!-- Source: PHP Documentation, php/doc-en, reference/pspell/functions/pspell-add-to-personal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pspell_add_to_personal

Add the word to a personal wordlist

# Description

    bool pspell_add_to_personal(PSpell\Dictionary $dictionary, string $word)

`pspell_add_to_personal` adds a word to the personal wordlist. If you used `pspell_new_config` with `pspell_config_personal` to open the dictionary, you can save the wordlist later with `pspell_save_wordlist`.

# Parameters

`dictionary`  

`word`  
The added word.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pspell_add_to_personal`

</div>

```
<?php
$pspell_config = pspell_config_create("en");
pspell_config_personal($pspell_config, "/var/dictionaries/custom.pws");
$pspell = pspell_new_config($pspell_config);

pspell_add_to_personal($pspell, "Vlad");
pspell_save_wordlist($pspell);
?>

    
```

</div>

# Notes

> [!NOTE]
> This function will not work unless you have pspell .11.2 and aspell .32.5 or later.
