<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-broker-describe.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_broker_describe

Enumerates the Enchant providers

# Description

    array enchant_broker_describe(EnchantBroker $broker)

Enumerates the Enchant providers and tells you some rudimentary information about them. The same info is provided through phpinfo().

# Parameters

# Return Values

Returns an `array` of available Enchant providers with their details.

# Errors/Exceptions

# Changelog

| Version | Description                                                      |
|---------|------------------------------------------------------------------|
| 8.0.0   | Prior to this version, the function returned `false` on failure. |

# Examples

<div class="example">

<div class="title">

List the backends provided by the given broker

</div>

```
<?php
$r = enchant_broker_init();
$bprovides = enchant_broker_describe($r);
echo "Current broker provides the following backend(s):\n";
print_r($bprovides);

?>

   
```

    Current broker provides the following backend(s):
    Array
    (
        [0] => Array
            (
                [name] => aspell
                [desc] => Aspell Provider
                [file] => /usr/lib/enchant/libenchant_aspell.so
            )

        [1] => Array
            (
                [name] => hspell
                [desc] => Hspell Provider
                [file] => /usr/lib/enchant/libenchant_hspell.so
            )

        [2] => Array
            (
                [name] => ispell
                [desc] => Ispell Provider
                [file] => /usr/lib/enchant/libenchant_ispell.so
            )

        [3] => Array
            (
                [name] => myspell
                [desc] => Myspell Provider
                [file] => /usr/lib/enchant/libenchant_myspell.so
            )

    )

       

</div>
