<!-- Source: PHP Documentation, php/doc-en, reference/pspell/functions/pspell-config-personal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pspell_config_personal

Set a file that contains personal wordlist

# Description

    bool pspell_config_personal(PSpell\Config $config, string $filename)

Set a file that contains personal wordlist. The personal wordlist will be loaded and used in addition to the standard one after you call `pspell_new_config`. The file is also the file where `pspell_save_wordlist` will save personal wordlist to.

`pspell_config_personal` should be used on a config before calling `pspell_new_config`.

# Parameters

`config`  

`filename`  
The personal wordlist. If the file does not exist, it will be created. The file should be writable by whoever PHP runs as (e.g. nobody).

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pspell_config_personal`

</div>

```
<?php
$pspell_config = pspell_config_create("en");
pspell_config_personal($pspell_config, "/var/dictionaries/custom.pws");
$pspell = pspell_new_config($pspell_config);
pspell_check($pspell, "thecat");
?>

    
```

</div>

# Notes

> [!NOTE]
> This function will not work unless you have pspell .11.2 and aspell .32.5 or later.
