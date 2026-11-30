<!-- Source: PHP Documentation, php/doc-en, reference/pspell/functions/pspell-config-mode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pspell_config_mode

Change the mode number of suggestions returned

# Description

    bool pspell_config_mode(PSpell\Config $config, int $mode)

`pspell_config_mode` should be used on a config before calling `pspell_new_config`. This function determines how many suggestions will be returned by `pspell_suggest`.

# Parameters

`config`  

`mode`  
The mode parameter is the mode in which spellchecker will work. There are several modes available:

- `PSPELL_FAST` - Fast mode (least number of suggestions)

- `PSPELL_NORMAL` - Normal mode (more suggestions)

- `PSPELL_BAD_SPELLERS` - Slow mode (a lot of suggestions)

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pspell_config_mode` Example

</div>

```
<?php
$pspell_config = pspell_config_create("en");
pspell_config_mode($pspell_config, PSPELL_FAST);
$pspell = pspell_new_config($pspell_config);
pspell_check($pspell, "thecat");
?>

    
```

</div>
