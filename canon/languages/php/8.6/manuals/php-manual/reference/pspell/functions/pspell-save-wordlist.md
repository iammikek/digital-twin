<!-- Source: PHP Documentation, php/doc-en, reference/pspell/functions/pspell-save-wordlist.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pspell_save_wordlist

Save the personal wordlist to a file

# Description

    bool pspell_save_wordlist(PSpell\Dictionary $dictionary)

`pspell_save_wordlist` saves the personal wordlist from the current session. The location of files to be saved specified with `pspell_config_personal` and (optionally) `pspell_config_repl`.

# Parameters

`dictionary`  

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
pspell_config_personal($pspell_config, "/tmp/dicts/newdict");
$pspell = pspell_new_config($pspell_config);

pspell_add_to_personal($pspell, "Vlad");
pspell_save_wordlist($pspell);
?>

    
```

</div>

# Notes

> [!NOTE]
> This function will not work unless you have pspell .11.2 and aspell .32.5 or later.
