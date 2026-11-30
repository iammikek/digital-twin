<!-- Source: PHP Documentation, php/doc-en, reference/pspell/functions/pspell-clear-session.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pspell_clear_session

Clear the current session

# Description

    bool pspell_clear_session(PSpell\Dictionary $dictionary)

`pspell_clear_session` clears the current session. The current wordlist becomes blank, and, for example, if you try to save it with `pspell_save_wordlist`, nothing happens.

# Parameters

`dictionary`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pspell_add_to_personal` Example

</div>

```
<?php
$pspell_config = pspell_config_create("en");
pspell_config_personal($pspell_config, "/var/dictionaries/custom.pws");
$pspell = pspell_new_config($pspell_config);

pspell_add_to_personal($pspell, "Vlad");
pspell_clear_session($pspell);
pspell_save_wordlist($pspell);    //"Vlad" will not be saved
?>

    
```

</div>
