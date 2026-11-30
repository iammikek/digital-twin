<!-- Source: PHP Documentation, php/doc-en, reference/pspell/functions/pspell-config-repl.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pspell_config_repl

Set a file that contains replacement pairs

# Description

    bool pspell_config_repl(PSpell\Config $config, string $filename)

Set a file that contains replacement pairs.

The replacement pairs improve the quality of the spellchecker. When a word is misspelled, and a proper suggestion was not found in the list, `pspell_store_replacement` can be used to store a replacement pair and then `pspell_save_wordlist` to save the wordlist along with the replacement pairs.

`pspell_config_repl` should be used on a config before calling `pspell_new_config`.

# Parameters

`config`  

`filename`  
The file should be writable by whoever PHP runs as (e.g. nobody).

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pspell_config_repl`

</div>

```
<?php
$pspell_config = pspell_config_create("en");
pspell_config_personal($pspell_config, "/var/dictionaries/custom.pws");
pspell_config_repl($pspell_config, "/var/dictionaries/custom.repl");
$pspell = pspell_new_config($pspell_config);
pspell_check($pspell, "thecat");
?>

    
```

</div>

# Notes

> [!NOTE]
> This function will not work unless you have pspell .11.2 and aspell .32.5 or later.
