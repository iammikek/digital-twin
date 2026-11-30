<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-broker-list-dicts.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_broker_list_dicts

Returns a list of available dictionaries

# Description

    array enchant_broker_list_dicts(EnchantBroker $broker)

Returns a list of available dictionaries with their details.

# Parameters

# Return Values

Returns an `array` of available dictionaries with their details.

# Errors/Exceptions

# Changelog

| Version | Description                                                      |
|---------|------------------------------------------------------------------|
| 8.0.0   | Prior to this version, the function returned `false` on failure. |

# Examples

<div class="example">

<div class="title">

List all available dictionaries for one broker

</div>

```
<?php
$r = enchant_broker_init();
$dicts = enchant_broker_list_dicts($r);
print_r($dicts);
?>

   
```

    Array
    (
        [0] => Array
            (
                [lang_tag] => de
                [provider_name] => aspell
                [provider_desc] => Aspell Provider
                [provider_file] => /usr/lib/enchant/libenchant_aspell.so
            )

        [1] => Array
            (
                [lang_tag] => de_DE
                [provider_name] => aspell
                [provider_desc] => Aspell Provider
                [provider_file] => /usr/lib/enchant/libenchant_aspell.so
            )

        [3] => Array
            (
                [lang_tag] => en
                [provider_name] => aspell
                [provider_desc] => Aspell Provider
                [provider_file] => /usr/lib/enchant/libenchant_aspell.so
            )

        [4] => Array
            (
                [lang_tag] => en_GB
                [provider_name] => aspell
                [provider_desc] => Aspell Provider
                [provider_file] => /usr/lib/enchant/libenchant_aspell.so
            )

        [5] => Array
            (
                [lang_tag] => en_US
                [provider_name] => aspell
                [provider_desc] => Aspell Provider
                [provider_file] => /usr/lib/enchant/libenchant_aspell.so
            )

        [6] => Array
            (
                [lang_tag] => hi_IN
                [provider_name] => myspell
                [provider_desc] => Myspell Provider
                [provider_file] => /usr/lib/enchant/libenchant_myspell.so
            )

    )

       

</div>

# See Also

enchant_broker_describe
